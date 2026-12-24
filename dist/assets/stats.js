/* MADIVA website statistics: consent-gated visit counter + public footer figures.
   Uses the existing Supabase counter (site_visit_track / site_stats_public). No IP or browser data stored. */
(function () {
  'use strict';
  var SB = 'https://mysdjdkgpwudrrrwdgag.supabase.co';
  var KEY = 'sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5'; // public publishable key (safe for frontend)
  var path = location.pathname.replace(/index\.html$/, '') || '/';
  if (/^\/admin(\/|$)/i.test(path)) return;               // never track admin area
  if (location.hash === '#notrack') { try { localStorage.setItem('madiva_no_track', '1'); } catch (e) {} }
  var noTrack = false; try { noTrack = localStorage.getItem('madiva_no_track') === '1'; } catch (e) {}
  var ua = navigator.userAgent || '';
  var isBot = navigator.webdriver === true || /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|preview|monitor|facebookexternalhit|curl|wget|python|phantom/i.test(ua);

  function rpc(fn, body) {
    return fetch(SB + '/rest/v1/rpc/' + fn, {
      method: 'POST', keepalive: true,
      headers: { 'Content-Type': 'application/json', apikey: KEY, Authorization: 'Bearer ' + KEY },
      body: JSON.stringify(body || {})
    }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  }
  function fmt(n) { return Number(n).toLocaleString('en-IN'); }

  function addCss() {
    if (document.getElementById('mdv-stats-css')) return;
    var l = document.createElement('link'); l.id = 'mdv-stats-css'; l.rel = 'stylesheet'; l.href = '/assets/stats.css';
    document.head.appendChild(l);
  }
  function renderFooter(s) {
    if (!s || typeof s.total_visitors !== 'number') return;      // show nothing rather than guess
    var host = document.querySelector('footer'); if (!host || document.getElementById('mdv-stats')) return;
    var d = document.createElement('section'); d.id = 'mdv-stats'; d.setAttribute('aria-label', 'MADIVA website statistics');
    d.innerHTML = '<h3>MADIVA WEBSITE STATISTICS</h3><ul>' +
      '<li><span>Total Visitors</span><b>' + fmt(s.total_visitors) + '</b></li>' +
      '<li><span>Today\u2019s Visitors</span><b>' + fmt(s.today_visitors) + '</b></li>' +
      '<li><span>This Month</span><b>' + fmt(s.month_visitors) + '</b></li>' +
      '<li><span>Total Page Views</span><b>' + fmt(s.page_views) + '</b></li></ul>' +
      '<p>Recorded visits only, counted in Indian Standard Time.</p>';
    host.insertBefore(d, host.firstChild);
  }
  function loadStats() { rpc('site_stats_public').then(renderFooter).catch(function () {}); }

  function sid() {
    try {
      var v = localStorage.getItem('madiva_vid');
      if (v && /^[A-Za-z0-9_-]{16,64}$/.test(v)) return v;
      var a = new Uint8Array(24); crypto.getRandomValues(a);
      v = Array.prototype.map.call(a, function (x) { return ('0' + x.toString(16)).slice(-2); }).join('');
      localStorage.setItem('madiva_vid', v); return v;
    } catch (e) { return null; }
  }
  function device() {
    if (/tablet|ipad/i.test(ua)) return 'tablet';
    if (/mobi|android|iphone/i.test(ua)) return 'mobile';
    return 'desktop';
  }
  function track() {
    if (isBot || noTrack) return;
    var k = 'mdv_pv_' + path, now = Date.now();
    try { var last = +sessionStorage.getItem(k) || 0; if (now - last < 30 * 60 * 1000) return; sessionStorage.setItem(k, String(now)); } catch (e) {}
    var id = sid(); if (!id) return;
    rpc('site_visit_track', { p_sid: id, p_page: path, p_ref: document.referrer || null, p_device: device() })
      .then(loadStats).catch(function () {});
  }

  function consent() { try { return localStorage.getItem('madiva_consent_v1'); } catch (e) { return null; } }
  function banner() {
    if (document.getElementById('mdv-consent')) return;
    var b = document.createElement('div'); b.id = 'mdv-consent'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookie notice');
    b.innerHTML = '<p>We use a small anonymous identifier to count website visits. No personal information is stored. See our <a href="/legal.html">Privacy information</a>.</p>' +
      '<div><button type="button" data-v="accepted">Accept</button><button type="button" data-v="declined">Decline</button></div>';
    b.addEventListener('click', function (e) {
      var v = e.target && e.target.getAttribute && e.target.getAttribute('data-v'); if (!v) return;
      try { localStorage.setItem('madiva_consent_v1', v); } catch (x) {}
      b.remove(); if (v === 'accepted') track();
    });
    document.body.appendChild(b);
  }

  function start() {
    addCss(); loadStats();
    var c = consent();
    if (c === 'accepted') track(); else if (c !== 'declined' && !isBot) banner();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
