# -*- coding: utf-8 -*-
"""MADIVA daily news and regulatory update engine (standard library only).

Usage: python tools/news/fetch_news.py --slot midnight|midday|manual [--offline-test FILE]

Reads tools/news/sources.json, collects items, de-duplicates against data/news-db.json,
validates, and only then writes data/news-db.json and data/news-status.json.
On failure it exits with status 1 WITHOUT touching the database or the success timestamp.
"""
import argparse, datetime as dt, hashlib, html, json, os, re, sys, time
import urllib.request, urllib.error, urllib.parse, urllib.robotparser
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA = os.path.join(ROOT, 'data')
DB = os.path.join(DATA, 'news-db.json')
STATUS = os.path.join(DATA, 'news-status.json')
ERRLOG = os.path.join(DATA, 'news-errors.log')
SOURCES = os.path.join(ROOT, 'tools', 'news', 'sources.json')
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
UA = 'MADIVA-NewsBot/1.0 (+https://skjha0590-boop.github.io/madiva-advisors/)'
MAX_ITEMS = 6000
MIN_SOURCES_OK = 3

CATEGORIES = ['GST', 'Income Tax', 'TDS / TCS', 'MCA / ROC', 'LLP', 'Labour', 'MSME / Udyam',
              'LEI / DGFT', 'RBI / FEMA / SEBI', 'Economy / Business', 'Other regulatory']
GROUP = {'GST': 'GST', 'Income Tax': 'Income Tax', 'TDS / TCS': 'Income Tax', 'MCA / ROC': 'MCA / ROC',
         'LLP': 'MCA / ROC', 'Labour': 'Labour', 'MSME / Udyam': 'Business', 'LEI / DGFT': 'Business',
         'RBI / FEMA / SEBI': 'Business', 'Economy / Business': 'Business', 'Other regulatory': 'Business'}

CAT_RULES = [
    ('TDS / TCS', r'\b(tds|tcs|traces|form\s?(24q|26q|27q|27eq|26as)|tax deducted|tax collected)\b'),
    ('LLP', r'\b(llp|limited liability partnership|form\s?(11|8)\b)'),
    ('MCA / ROC', r'\b(mca|roc|registrar of companies|companies act|companies \(|aoc-?4|mgt-?7|dpt-?3|msme-?1|ministry of corporate affairs|nclt|nclat|ibc|insolvency)\b'),
    ('GST', r'\b(gst|gstn|gstr|cbic|igst|cgst|sgst|input tax credit|itc\b|e-?invoice|e-?way bill|gst council)\b'),
    ('Income Tax', r'\b(income[- ]tax|cbdt|itr\b|itat|advance tax|assessment|income tax act|tax audit|3cd|refund|faceless)\b'),
    ('Labour', r'\b(epfo|epf\b|provident fund|esic|esi\b|labour code|professional tax|gratuity|minimum wage|uan)\b'),
    ('MSME / Udyam', r'\b(msme|udyam|samadhaan|micro,? small)\b'),
    ('LEI / DGFT', r'\b(dgft|iec\b|import export code|legal entity identifier|lei\b|foreign trade policy|export promotion|rodtep|advance authori[sz]ation)\b'),
    ('RBI / FEMA / SEBI', r'\b(rbi|reserve bank|fema|sebi|repo rate|monetary policy|nbfc|foreign exchange|ecb\b|fdi\b)\b'),
    ('Economy / Business', r'\b(gdp|inflation|economy|economic|exports?|imports?|industrial production|pmi|fiscal|budget|trade deficit|sensex|nifty|corporate)\b'),
]

DOC_RULES = [  # (regex, type)  applied only to OFFICIAL sources
    (r'\bnotification\b', 'Official notification'),
    (r'\bcircular\b|\binstruction no\b|\bmaster direction\b', 'Official circular'),
    (r'\badvisory\b|\bportal\b|\butility\b|\bfunctionality\b|\bdowntime\b|\bnews and updates\b', 'Official portal advisory'),
    (r'\bpress release\b|\bpr no\b', 'Official press release'),
    (r'\border\b|\bpublic notice\b', 'Official order or public notice'),
]
COURT_RE = r'\b(supreme court|high court|itat|cestat|nclt|nclat|tribunal|aar\b|appellate authority)\b'
CHANGE_RE = r'\b(extend|extension|extended|waive|waiver|amnesty|new rule|notif(y|ied|ies)|deadline|due date|last date|mandatory|scrap|abolish|penalty|relief|clarif(y|ies|ied))\b'
EFFECTIVE_RE = re.compile(r'(?:w\.?e\.?f\.?|with effect from|effective(?: from| on)?|come[s]? into (?:force|effect) on|from)\s*[:\-]?\s*'
                          r'(\d{1,2}(?:st|nd|rd|th)?[\s\-]+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*[\s,\-]+\d{4}|\d{1,2}[./-]\d{1,2}[./-]\d{2,4})', re.I)
NOTIF_RE = re.compile(r'\b(Notification|Circular|Order|Instruction|Press Release)\s*(?:No\.?|Number|Nos?\.)?\s*[:\-]?\s*'
                      r'(\d{1,3}\s*/\s*\d{4}(?:\s*[-\u2013]\s*[A-Za-z][A-Za-z ()\.]{0,25})?|[A-Z]{2,8}/[\w\-./()]{3,40}|[A-Z0-9\-]{2,12}\.?\s?[\w/\-]{2,30}/\d{4}[\w\-./]*)', re.I)

GUIDE = {  # honest, rule-based guidance. Always labelled auto-generated on the site.
    'GST': ('Registered persons under GST. Exact scope depends on the text of the source.',
            'Can affect return filing, input tax credit, invoicing, refunds or notices, depending on the content.',
            'Read the full text at the source, check which clients are covered, and update the GST calendar if a date or procedure changes.'),
    'Income Tax': ('Taxpayers and deductors under the Income-tax law. Check the source for the exact class covered.',
                   'May affect return filing, tax computation, audit, refunds or e-proceedings.',
                   'Read the source, identify affected clients and the applicable tax year, and update the filing plan.'),
    'TDS / TCS': ('Deductors and collectors, and their deductees. Check the source for the form and section covered.',
                  'May affect TDS or TCS deduction, deposit, statement filing or certificates.',
                  'Check the form, section and due date at the source and adjust the TDS/TCS calendar.'),
    'MCA / ROC': ('Companies and LLPs as stated in the source. Class of company may matter.',
                  'May change ROC filing forms, due dates, fees or governance requirements.',
                  'Confirm the form, due date and applicability on the MCA portal before filing.'),
    'LLP': ('Limited liability partnerships as stated in the source.',
            'May change LLP filing forms, dates, fees or compliance duties.',
            'Confirm on the MCA portal and update the LLP compliance tracker.'),
    'Labour': ('Employers and employees covered by the relevant fund or Act. Check the source.',
               'May affect PF, ESI or professional tax registration, contribution or return duties.',
               'Verify on the EPFO, ESIC or State portal and update payroll compliance steps.'),
    'MSME / Udyam': ('Micro, small and medium enterprises, and entities registered or planning to register on Udyam.',
                     'May affect registration, benefits, payment-timeline rights or classification.',
                     'Check the Udyam portal and review each affected client.'),
    'LEI / DGFT': ('Importers, exporters and entities using LEI or IEC. Check the source.',
                   'May affect trade policy, licences, IEC or LEI requirements.',
                   'Check the DGFT or LEI authority source and review export-import clients.'),
    'RBI / FEMA / SEBI': ('Banks, regulated entities, foreign-exchange transactions or listed companies, as stated in the source.',
                          'May affect banking, remittance, FEMA reporting or capital-market compliance.',
                          'Read the source and assess impact on clients with cross-border or listed-entity matters.'),
    'Economy / Business': ('General business awareness. Not a legal requirement.',
                           'Context for planning, credit and pricing decisions.',
                           'No filing action. Use as background reading.'),
    'Other regulatory': ('Not classified. Check the source.', 'Unknown until the source is read.', 'Read the source.'),
}


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def ist_str(d):
    return d.astimezone(IST).strftime('%Y-%m-%dT%H:%M:%S+05:30')


def log(msg):
    print('[%s] %s' % (now_utc().strftime('%H:%M:%S'), msg), flush=True)


def clean(s, n=None):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    s = re.sub(r'\s+', ' ', s).strip()
    if n and len(s) > n:
        s = s[:n - 1].rsplit(' ', 1)[0] + '\u2026'
    return s


def http_get(url, tries=3, timeout=25):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*', 'Accept-Language': 'en-IN,en;q=0.8'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read(3_000_000)
                enc = r.headers.get_content_charset() or 'utf-8'
                return data.decode(enc, 'replace')
        except urllib.error.HTTPError as ex:
            last = 'HTTP %s' % ex.code
            if ex.code in (401, 403, 404, 410):  # access control or missing: do not hammer or bypass
                break
            if ex.code == 429:
                time.sleep(min(int(ex.headers.get('Retry-After', '20') or 20), 60))
        except Exception as ex:  # network, timeout, SSL
            last = '%s: %s' % (type(ex).__name__, str(ex)[:120])
        time.sleep((2, 6, 12)[min(i, 2)])
    raise RuntimeError(last or 'unknown error')


_robots = {}


def robots_ok(url):
    p = urllib.parse.urlparse(url)
    base = '%s://%s' % (p.scheme, p.netloc)
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            txt = http_get(base + '/robots.txt', tries=1, timeout=12)
            rp.parse(txt.splitlines())
            _robots[base] = rp
        except Exception:
            _robots[base] = None  # robots unreadable: proceed (public page, polite single request)
    rp = _robots[base]
    return True if rp is None else rp.can_fetch(UA, url)


def parse_date(s):
    if not s:
        return None
    try:
        d = parsedate_to_datetime(s.strip())
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d
    except Exception:
        pass
    try:
        d = dt.datetime.fromisoformat(s.strip().replace('Z', '+00:00'))
        if d.tzinfo is None:
            d = d.replace(tzinfo=IST)
        return d
    except Exception:
        return None


DATE_IN_TEXT = re.compile(r'(\d{1,2})[\s\-/.](jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*[\s\-/.,]+(\d{4})|(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})', re.I)
MON = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}


def date_from_text(s):
    m = DATE_IN_TEXT.search(s or '')
    if not m:
        return None
    try:
        if m.group(1):
            return dt.datetime(int(m.group(3)), MON[m.group(2).lower()[:3]], int(m.group(1)), tzinfo=IST)
        return dt.datetime(int(m.group(6)), int(m.group(5)), int(m.group(4)), tzinfo=IST)
    except Exception:
        return None


def parse_feed(xml_text):
    xml_text = re.sub(r'^\ufeff', '', xml_text.strip())
    root = ET.fromstring(xml_text.encode('utf-8'))
    out = []
    for it in list(root.iter('item')) + [e for e in root.iter() if e.tag.endswith('}entry')]:
        def g(*names):
            for ch in it:
                t = ch.tag.split('}')[-1]
                if t in names:
                    if t == 'link' and ch.get('href'):
                        return ch.get('href')
                    return (ch.text or '').strip()
            return ''
        out.append({'title': clean(g('title')), 'link': g('link', 'guid'), 'date': parse_date(g('pubDate', 'published', 'updated', 'date')),
                    'summary': clean(g('description', 'summary', 'content'), 300), 'src_name': clean(g('source'))})
    return out


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items, self._href, self._txt, self._ctx = [], None, [], []
        self._ctxbuf = ''

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self._href = dict(attrs).get('href')
            self._txt = []

    def handle_data(self, data):
        if self._href is not None:
            self._txt.append(data)
        else:
            self._ctxbuf = (self._ctxbuf + ' ' + data)[-200:]

    def handle_endtag(self, tag):
        if tag == 'a' and self._href is not None:
            t = re.sub(r'\s+', ' ', ''.join(self._txt)).strip()
            if t:
                self.items.append((t, self._href, self._ctxbuf))
            self._href = None
            self._ctxbuf = ''


HTML_KEYS = re.compile(r'notification|circular|advisory|advisories|extension|extended|due date|last date|public notice|press release|instruction no|clarification|deadline|e-?invoic|gstr-?\d|itr-?\d|form\s?\d|waiver|amnesty|order no|order dated', re.I)
GENERIC_TITLES = re.compile(r'(applicable to me|know your|how to|click here|learn more|view all|read more|sitemap|contact us|faq|help)', re.I)


def html_title_ok(t):
    return bool(HTML_KEYS.search(t)) and not GENERIC_TITLES.search(t) and len(t) >= 28


NAV_NOISE = re.compile(r'^(home|about|contact|login|register|sitemap|faq|help|skip|search|menu|read more|view all|more|click here|download app|privacy|disclaimer|accessibility|hyperlink|terms|feedback|careers|rti)\b', re.I)


def fetch_html(src):
    url = src['url']
    if not robots_ok(url):
        raise RuntimeError('blocked by robots.txt (respected)')
    txt = http_get(url)
    p = Anchors()
    p.feed(txt)
    seen, out = set(), []
    for t, href, ctx in p.items:
        if len(t) > 260 or NAV_NOISE.match(t) or not html_title_ok(t):
            continue
        if not href or href.startswith(('#', 'javascript:', 'mailto:', 'tel:')):
            continue
        link = urllib.parse.urljoin(url, href)
        if link in seen:
            continue
        seen.add(link)
        d = date_from_text(t) or date_from_text(ctx)
        out.append({'title': clean(t), 'link': link, 'date': d, 'summary': '', 'src_name': ''})
        if len(out) >= 25:
            break
    if not out:
        raise RuntimeError('page read but no recognisable update links found (page may need JavaScript)')
    return out


def classify(title, summary, default):
    blob = (title + ' ' + summary).lower()
    for cat, rx in CAT_RULES:
        if re.search(rx, blob, re.I):
            return cat
    return default or 'Other regulatory'


PRIVATE_RE = re.compile(r'recovery certificate|notice of demand|\[defaulter\]|\bdefaulter\b|\b[A-Z]{5}[0-9]{4}[A-Z]\b|attachment of bank account|notice of attachment', re.I)
def is_private_notice(*parts):
    """Notices that name private persons or carry PAN are never published on the public site."""
    t = ' '.join(p or '' for p in parts)
    return bool(re.search(r'\b[A-Z]{5}[0-9]{4}[A-Z]\b', t)) or bool(re.search(r'recovery certificate|notice of demand|defaulter|attachment of (?:bank|demat)|notice of attachment', t, re.I))

def make_item(src, raw):
    title, summary = raw['title'], raw['summary']
    if is_private_notice(title, summary):
        return None
    if not title or not raw['link'] or not raw['link'].lower().startswith(('http://', 'https://')):
        return None
    blob = title + ' ' + summary
    cat = classify(title, summary, src.get('default_category'))
    official = bool(src.get('official'))
    if official:
        dtype = 'Official portal advisory' if src['kind'] == 'html' and not re.search(r'notification|circular|order', title, re.I) else 'Official announcement'
        for rx, t in DOC_RULES:
            if re.search(rx, title, re.I):
                dtype = t
                break
        status = 'Official source'
    else:
        if re.search(COURT_RE, blob, re.I):
            dtype, status = 'Court or tribunal decision (as reported)', 'Pending Verification'
        elif re.search(CHANGE_RE, blob, re.I):
            dtype, status = 'News report', 'Pending Verification'
        else:
            dtype, status = 'News report', 'Reported - not an official notification'
    m_n = NOTIF_RE.search(blob)
    m_e = EFFECTIVE_RE.search(blob)
    d = raw['date']
    app, imp, act = GUIDE.get(cat, GUIDE['Other regulatory'])
    if not official:
        act = 'Do not act on this report alone. Confirm on the official website first. ' + act
    iid = hashlib.sha1(re.sub(r'\W+', '', ((src['id'] + title) if src['kind'] == 'html' else (urllib.parse.urlsplit(raw['link'])._replace(query='', fragment='').geturl() if official else title)).lower()).encode()).hexdigest()[:16]
    return {
        'id': iid, 'headline': title, 'summary': summary,
        'published': ist_str(d) if d else None, 'date_known': bool(d),
        'authority': src['authority'] if official else (raw.get('src_name') or 'Publisher not stated'),
        'source_name': src['name'], 'source_id': src['id'],
        'doc_number': ('%s %s' % (m_n.group(1).title(), re.sub(r'\s+', ' ', m_n.group(2)).strip())) if m_n else None,
        'effective_date': m_e.group(1) if m_e else None,
        'applicability': app, 'implications': imp, 'action': act,
        'link': raw['link'], 'category': cat, 'group': GROUP.get(cat, 'Business'),
        'doc_type': dtype, 'status': status, 'official': official,
        'first_seen': ist_str(now_utc()),
    }


def load_json(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return default


def validate(db):
    errs, ids = [], set()
    if not isinstance(db, list):
        return ['database is not a list']
    for i, it in enumerate(db):
        for k in ('id', 'headline', 'link', 'category', 'doc_type', 'status', 'first_seen', 'authority'):
            if not it.get(k):
                errs.append('item %d missing %s' % (i, k))
        if it.get('id') in ids:
            errs.append('duplicate id %s' % it.get('id'))
        ids.add(it.get('id'))
        if it.get('link') and not it['link'].lower().startswith(('http://', 'https://')):
            errs.append('item %d bad link' % i)
        if it.get('category') not in CATEGORIES:
            errs.append('item %d bad category %s' % (i, it.get('category')))
        if it.get('official') and it.get('status') != 'Official source':
            errs.append('item %d official flag mismatch' % i)
        if it.get('published'):
            d = parse_date(it['published'])
            if not d or d > now_utc() + dt.timedelta(days=2):
                errs.append('item %d invalid or future date %s' % (i, it.get('published')))
    return errs[:20]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--slot', default='manual')
    ap.add_argument('--offline-test', help='read feed XML from this file instead of the network (unit test)')
    a = ap.parse_args()
    os.makedirs(DATA, exist_ok=True)
    cfg = load_json(SOURCES, {}).get('sources', [])
    db = load_json(DB, [])
    status = load_json(STATUS, {})
    html_ids = {x['id'] for x in cfg if x['kind'] == 'html'}
    before = len(db)
    seen_pair = set()
    keep = []
    for it in db:
        if is_private_notice(it.get('headline'), it.get('summary'), it.get('detail')):
            continue
        if it.get('source_id') in html_ids:
            key = (it['source_id'], it['headline'])
            if not html_title_ok(it['headline']) or key in seen_pair:
                continue
            seen_pair.add(key)
        keep.append(it)
    db = keep
    if before != len(db):
        log('Purged %d low-quality or duplicate scraped entries' % (before - len(db)))
    existing = {it['id'] for it in db}
    started = now_utc()
    per, new_items, ok_count = {}, [], 0
    prev_src = status.get('sources', {})
    for src in cfg:
        rec = {'name': src['name'], 'official': bool(src.get('official')), 'url': src['url'], 'ok': False, 'items': 0, 'new': 0, 'error': None,
               'last_ok': (prev_src.get(src['id']) or {}).get('last_ok')}
        try:
            if a.offline_test:
                raws = parse_feed(open(a.offline_test, encoding='utf-8').read())
            elif src['kind'] == 'rss':
                last_ex = None
                for u in [src['url']] + src.get('alt_urls', []):
                    try:
                        raws = parse_feed(http_get(u, tries=2))
                        last_ex = None
                        break
                    except Exception as ex2:
                        last_ex = ex2
                if last_ex:
                    raise last_ex
            else:
                raws = fetch_html(src)
            if src.get('filter'):
                rx = re.compile(src['filter'], re.I)
                raws = [r for r in raws if rx.search(r['title'] + ' ' + r['summary'])]
            raws = raws[:src.get('limit', 40)]
            for r in raws:
                it = make_item(src, r)
                if not it:
                    continue
                rec['items'] += 1
                if it['id'] not in existing:
                    existing.add(it['id'])
                    new_items.append(it)
                    rec['new'] += 1
            rec['ok'] = True
            rec['last_ok'] = ist_str(now_utc())
            ok_count += 1
            log('OK   %-14s items=%d new=%d' % (src['id'], rec['items'], rec['new']))
        except Exception as ex:
            rec['error'] = str(ex)[:200]
            log('FAIL %-14s %s' % (src['id'], rec['error']))
        per[src['id']] = rec
        if a.offline_test:
            break
        time.sleep(1.2)  # be polite between sources

    problems = []
    if ok_count < MIN_SOURCES_OK and not a.offline_test:
        problems.append('only %d source(s) read successfully (minimum %d)' % (ok_count, MIN_SOURCES_OK))
    merged = new_items + db
    merged.sort(key=lambda x: (x.get('published') or x['first_seen']), reverse=True)
    merged = merged[:MAX_ITEMS]
    problems += validate(merged)

    status.update({'last_attempt': ist_str(started), 'last_slot': a.slot, 'sources': per,
                   'sources_ok': ok_count, 'sources_total': len(cfg)})
    if problems:
        status['last_error'] = '; '.join(problems)[:500]
        # Keep the old database and the old success timestamp: never show a false success.
        with open(os.path.join(DATA, 'news-status.failed.json'), 'w', encoding='utf-8') as f:
            json.dump(status, f, indent=1, ensure_ascii=False)
        with open(ERRLOG, 'a', encoding='utf-8') as f:
            f.write('%s slot=%s FAILED: %s\n' % (ist_str(started), a.slot, status['last_error']))
        log('RUN FAILED: ' + status['last_error'])
        return 1
    status['last_success'] = ist_str(now_utc())
    status['last_success_slot'] = a.slot
    status['last_new_items'] = len(new_items)
    status['total_items'] = len(merged)
    status['last_error'] = None
    tmp = DB + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(merged, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(tmp, DB)
    with open(STATUS, 'w', encoding='utf-8') as f:
        json.dump(status, f, indent=1, ensure_ascii=False)
    log('RUN OK: sources %d/%d, new items %d, total %d' % (ok_count, len(cfg), len(new_items), len(merged)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
