# -*- coding: utf-8 -*-
"""MADIVA notification-ticker feed builder (standard library only).

Reads OFFICIAL sources only (tools/ticker/sources.json), keeps items for GST, Income Tax, TDS/TCS, ROC/MCA, LLP,
EPF, ESI and West Bengal Professional Tax, assigns a priority, removes expired items and duplicates, and writes:
  data/ticker-feed.json    the items the website ticker shows
  data/ticker-status.json  per-source evidence (read OK / failed, item counts, errors) and the last successful update
Nothing is invented: if no source can be read, the old feed is kept and the status says so.
Usage: python tools/ticker/build_ticker.py [--offline FILE_XML]
"""
import argparse, datetime as dt, hashlib, json, os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'news'))
import fetch_news as fn  # reuse the audited fetchers (robots.txt respected, no login, no CAPTCHA bypass)

DATA = os.path.join(ROOT, 'data')
FEED = os.path.join(DATA, 'ticker-feed.json')
STATUS = os.path.join(DATA, 'ticker-status.json')
IST = fn.IST
MAX_ITEMS = 40
EXPIRY_DAYS = {'Urgent': 10, 'Important': 21, 'Normal': 21}

# ticker category -> regex on title/summary (first match wins; order matters)
TCAT = [
    ('West Bengal PT', r'professional tax.*(west bengal|\bwb\b)|(west bengal|\bwb\b).*professional tax|wbpt|west bengal.*(commercial tax|directorate)'),
    ('TDS / TCS', r'\b(tds|tcs|traces|form\s?(24q|26q|27q|27eq|26as|15g|15h|16a?)|tax deducted|tax collected)\b'),
    ('LLP', r'\b(llp|limited liability partnership)\b'),
    ('ROC / MCA', r'\b(mca|roc|registrar of companies|companies act|companies \(|aoc-?4|mgt-?7|dpt-?3|msme-?1|ministry of corporate affairs|mca21|v3 portal)\b'),
    ('GST', r'\b(gst|gstn|gstr-?\w*|cbic|igst|cgst|sgst|input tax credit|e-?invoice|e-?way bill|gst council)\b'),
    ('Income Tax', r'\b(income[- ]tax|cbdt|itr\b|itr-?\d|advance tax|tax audit|3cd|e-?filing|income tax act|faceless|form\s?\d{1,3}[a-z]?)\b'),
    ('EPF', r'\b(epfo|epf\b|provident fund|ecr\b|uan\b|pension scheme|employees.? deposit)\b'),
    ('ESI', r'\b(esic|esi\b|employees.? state insurance)\b'),
]
URGENT_RE = re.compile(r'\b(extend(?:ed|s)?|extension|last date|due date|deadline|waiver|amnesty|late fee|penalt(?:y|ies)|mandatory|discontinu\w*|no longer|will be (?:blocked|disabled)|downtime|ends? on)\b', re.I)
IMPORTANT_RE = re.compile(r'\b(notification|circular|order|advisory|instruction|press release|public notice|clarification|amendment|rules?)\b', re.I)


def tcat(title, summary, hint):
    blob = (title + ' ' + (summary or '')).lower()
    for c, rx in TCAT:
        if re.search(rx, blob, re.I):
            return c
    return hint  # source default (already one of the ticker categories) or None


def prio(title, cat):
    if URGENT_RE.search(title):
        return 'Urgent'
    if IMPORTANT_RE.search(title):
        return 'Important'
    return 'Normal'


def iso_date(d):
    return d.astimezone(IST).strftime('%Y-%m-%d')


def load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return default


def collect(offline=None):
    cfg = load(os.path.join(HERE, 'sources.json'), {}).get('sources', [])
    prev = load(STATUS, {})
    prev_src = prev.get('sources', {})
    per, found = {}, []
    ok_count = 0
    for src in cfg:
        rec = {'name': src['name'], 'official': True, 'url': src['url'], 'ok': False, 'read': 0, 'relevant': 0,
               'error': None, 'last_ok': (prev_src.get(src['id']) or {}).get('last_ok')}
        try:
            if offline:
                raws = fn.parse_feed(open(offline, encoding='utf-8').read())
            elif src['kind'] == 'rss':
                raws, last = None, None
                for u in [src['url']] + src.get('alt_urls', []):
                    try:
                        raws = fn.parse_feed(fn.http_get(u, tries=2)); break
                    except Exception as ex:
                        last = ex
                if raws is None:
                    raise last
            else:
                raws = fn.fetch_html(src)
            rec['read'] = len(raws)
            for r in raws[:60]:
                title = r['title']
                if not title or not r['link'] or fn.is_private_notice(title, r.get('summary')):
                    continue
                if not r['link'].lower().startswith('https://') and not r['link'].lower().startswith('http://'):
                    continue
                cat = tcat(title, r.get('summary'), src.get('default_category'))
                if not cat:
                    continue
                rec['relevant'] += 1
                found.append({'title': title, 'link': r['link'], 'date': r['date'], 'cat': cat, 'sid': src['id'],
                              'source': src['name'], 'authority': src.get('authority', src['name'])})
            rec['ok'] = True
            rec['last_ok'] = fn.ist_str(fn.now_utc())
            ok_count += 1
            fn.log('OK   %-14s read=%d relevant=%d' % (src['id'], rec['read'], rec['relevant']))
        except Exception as ex:
            rec['error'] = str(ex)[:200]
            fn.log('FAIL %-14s %s' % (src['id'], rec['error']))
        per[src['id']] = rec
        if offline:
            break
        time.sleep(1.2)
    return cfg, per, found, ok_count


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--offline'); a = ap.parse_args()
    os.makedirs(DATA, exist_ok=True)
    started = fn.now_utc()
    today = started.astimezone(IST).date()
    cfg, per, found, ok_count = collect(a.offline)
    old = load(FEED, {}).get('items', [])
    by_id = {it['id']: it for it in old}
    new = 0
    for f in found:
        key = re.sub(r'\W+', '', (f['sid'] + f['title']).lower())
        iid = hashlib.sha1(key.encode()).hexdigest()[:14]
        d = f['date']
        # ignore dates in the future or stale items on first sight
        if d and d.astimezone(IST).date() > today + dt.timedelta(days=1):
            d = None
        if iid in by_id:
            if d and not by_id[iid].get('published'):
                by_id[iid]['published'] = iso_date(d)
            continue
        if d and (today - d.astimezone(IST).date()).days > EXPIRY_DAYS['Normal']:
            continue  # too old to be a "daily update"
        p = prio(f['title'], f['cat'])
        by_id[iid] = {'id': iid, 'title': f['title'][:220], 'category': f['cat'], 'priority': p,
                      'published': iso_date(d) if d else None, 'first_seen': today.isoformat(),
                      'source': f['source'], 'authority': f['authority'], 'link': f['link'], 'official': True}
        new += 1
    # expiry + dedupe by normalised title
    keep, seen_t = [], set()
    for it in sorted(by_id.values(), key=lambda x: (x.get('published') or x['first_seen']), reverse=True):
        base = dt.date.fromisoformat(it.get('published') or it['first_seen'])
        life = EXPIRY_DAYS.get(it['priority'], 21)
        exp = base + dt.timedelta(days=life)
        if exp < today:
            continue
        t = re.sub(r'\W+', '', it['title'].lower())
        if t in seen_t:
            continue
        seen_t.add(t)
        it['expires'] = exp.isoformat()
        keep.append(it)
    keep = keep[:MAX_ITEMS]
    # notification history: every item ever shown is retained (de-duplicated by id) after it expires from the active ticker
    hist = {h['id']: h for h in load(FEED, {}).get('history', []) if isinstance(h, dict) and h.get('id')}
    for it in sorted(by_id.values(), key=lambda x: (x.get('published') or x['first_seen']), reverse=True):
        hist.setdefault(it['id'], {k: it.get(k) for k in ('id', 'title', 'category', 'priority', 'published', 'first_seen', 'source', 'authority', 'link', 'official')})
    history = sorted(hist.values(), key=lambda h: (h.get('published') or h.get('first_seen') or ''), reverse=True)[:300]

    st = load(STATUS, {})
    st.update({'last_attempt': fn.ist_str(started), 'sources': per, 'sources_ok': ok_count, 'sources_total': len(cfg)})
    failed = ok_count == 0 and not a.offline
    if not failed:
        st['last_success'] = fn.ist_str(fn.now_utc())
        st['last_error'] = None
        st['new_items'] = new
        st['feed_items'] = len(keep)
        with open(FEED, 'w', encoding='utf-8') as f:
            json.dump({'generated': fn.ist_str(started), 'items': keep, 'history': history}, f, ensure_ascii=False, separators=(',', ':'))
    else:
        st['last_error'] = 'No official source could be read in this run; the previous feed is kept.'
        if not os.path.exists(FEED):
            with open(FEED, 'w', encoding='utf-8') as f:
                json.dump({'generated': None, 'items': []}, f)
    st.setdefault('last_success', None)
    with open(STATUS, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1, ensure_ascii=False)
    fn.log('DONE ok=%d/%d new=%d feed=%d %s' % (ok_count, len(cfg), new, len(keep), 'FAILED' if failed else ''))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
