(function () {
  "use strict";
  var PROTECTED = ["account.html", "client-portal.html", "client-login.html", "client-signup.html", "client-dashboard.html", "offline.html", "resource-workspace.html", "404.html", "qr.html", "admin/ (all admin pages)", "google*.html (verification files)"];
  function e(t) { return String(null == t ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  window.seoadmin = function () {
    var A = window.MADIVA_ADMIN, out = document.getElementById("out"), TOK = window.TOK;
    var pages = [], saved = {}, pend = {}, tab = "pages", status = {};

    out.innerHTML =
      '<h2>SEO Indexing Control</h2>' +
      '<p class="muted">Choose which public pages Google may index, and edit titles, descriptions and canonical links. Private pages (admin, client login/portal, account) are locked and always noindex. ' +
      'The website is static: saved changes appear on the live site at the next automatic deploy (runs twice daily) or when a deploy is run manually. Nothing here edits robots.txt.</p>' +
      '<div class="tabs"><button data-t="pages">Pages</button> <button data-t="prev">Preview &amp; apply</button> <button data-t="aud">Audit log</button> <button data-t="ver">Verify live</button> <button data-t="lock">Protected pages</button></div>' +
      '<div id="sq_m" role="status" style="margin:8px 0;font-weight:600"></div><div id="sq_b"></div>';
    Array.prototype.forEach.call(out.querySelectorAll(".tabs button"), function (b) { b.onclick = function () { tab = b.getAttribute("data-t"); draw(); }; });

    function msg(t, ok) { var m = document.getElementById("sq_m"); m.style.color = ok ? "#17562b" : "#7a1c1c"; m.textContent = t; }
    function err(r) { return (r && r.body && (r.body.message || r.body.error)) || "Not permitted."; }

    function load() {
      var a = fetch("../assets/seo-pages.json?_=" + Date.now()).then(function (r) { return r.json(); }).then(function (j) { pages = j.pages || []; });
      var b = fetch("../assets/seo-status.json?_=" + Date.now()).then(function (r) { return r.json(); }).then(function (j) { status = j; }).catch(function () { });
      var c = A.rpc("seo_admin_list", {}, TOK).then(function (r) {
        if (r.ok) { (r.body || []).forEach(function (x) { saved[x.page] = x; }); } else { msg(err(r) + " (If this is the first use, the Phase 27 database migration has not been applied yet - settings can be viewed but not saved.)", false); }
      });
      Promise.all([a, b, c]).then(draw).catch(function () { msg("Could not load page list.", false); });
    }

    function cur(p) {
      var s = saved[p.page] || {}, q = pend[p.page] || {};
      return {
        mode: q.index_mode || s.index_mode || (p.robots.indexOf("noindex") > -1 && !s.index_mode ? "noindex" : "index"),
        title: q.title !== undefined ? q.title : (s.title_override || ""),
        desc: q.description !== undefined ? q.description : (s.desc_override || ""),
        canon: q.canonical !== undefined ? q.canonical : (s.canonical_override || "")
      };
    }
    function setP(pg, k, v) { pend[pg] = pend[pg] || {}; pend[pg][k] = v; }

    function draw() {
      Array.prototype.forEach.call(out.querySelectorAll(".tabs button"), function (b) { b.style.fontWeight = b.getAttribute("data-t") === tab ? "700" : "400"; });
      var b = document.getElementById("sq_b");
      if (tab === "pages") return drawPages(b);
      if (tab === "prev") return drawPrev(b);
      if (tab === "aud") return drawAudit(b);
      if (tab === "ver") return drawVerify(b);
      b.innerHTML = "<p>These pages are permanently noindex or excluded and cannot be changed from this panel:</p><ul>" + PROTECTED.map(function (x) { return "<li>" + e(x) + "</li>"; }).join("") + "</ul>" +
        "<p class='muted'>They are noindex (not robots.txt-blocked, except /admin/) so Google can read the noindex. Blocking a page in robots.txt does not remove it from search; the page must stay crawlable with a noindex tag.</p>";
    }

    function drawPages(b) {
      var q = (document.getElementById("sq_q") || {}).value || "";
      b.innerHTML = '<input id="sq_q" placeholder="Filter pages" value="' + e(q) + '" style="margin-bottom:8px">' +
        '<div style="overflow:auto"><table><thead><tr><th>Page</th><th>Indexing</th><th>Title (blank = default)</th><th>Description</th><th>Canonical</th><th>Sitemap</th></tr></thead><tbody>' +
        pages.filter(function (p) { return !q || p.page.indexOf(q) > -1; }).map(function (p, i) {
          var c = cur(p);
          return '<tr data-p="' + e(p.page) + '"><td>' + e(p.page) + '</td>' +
            '<td><select class="m"><option value="index"' + (c.mode === "index" ? " selected" : "") + '>Index</option><option value="noindex"' + (c.mode === "noindex" ? " selected" : "") + '>Noindex</option></select></td>' +
            '<td><input class="t" maxlength="70" value="' + e(c.title) + '" placeholder="' + e(p.title) + '"></td>' +
            '<td><input class="d" maxlength="170" value="' + e(c.desc) + '" placeholder="' + e((p.description || "").slice(0, 60)) + '"></td>' +
            '<td><input class="c" maxlength="120" value="' + e(c.canon) + '" placeholder="' + e(p.canonical) + '"></td>' +
            '<td>' + (p.in_sitemap ? "In" : "Out") + '</td></tr>';
        }).join("") + "</tbody></table></div><p class='muted'>Changes are held here until you review and apply them on the Preview &amp; apply tab.</p>";
      document.getElementById("sq_q").oninput = function () { drawPages(b); document.getElementById("sq_q").focus(); };
      Array.prototype.forEach.call(b.querySelectorAll("tbody tr"), function (tr) {
        var pg = tr.getAttribute("data-p");
        tr.querySelector(".m").onchange = function () { setP(pg, "index_mode", this.value); };
        tr.querySelector(".t").onchange = function () { setP(pg, "title", this.value.trim()); };
        tr.querySelector(".d").onchange = function () { setP(pg, "description", this.value.trim()); };
        tr.querySelector(".c").onchange = function () { setP(pg, "canonical", this.value.trim()); };
      });
    }

    function diffs() {
      var rows = [];
      Object.keys(pend).forEach(function (pg) {
        var p = pages.filter(function (x) { return x.page === pg; })[0]; if (!p) return;
        var s = saved[pg] || {}, q = pend[pg];
        [["index_mode", "Indexing", s.index_mode || "index"], ["title", "Title", s.title_override || ""], ["description", "Description", s.desc_override || ""], ["canonical", "Canonical", s.canonical_override || ""]].forEach(function (f) {
          if (q[f[0]] !== undefined && q[f[0]] !== f[2]) rows.push({ page: pg, key: f[0], label: f[1], from: f[2], to: q[f[0]] });
        });
      });
      return rows;
    }
    function problem(d) {
      if (d.key === "title" && d.to && (d.to.length < 10 || d.to.length > 70)) return "Title must be 10 to 70 characters";
      if (d.key === "description" && d.to && (d.to.length < 50 || d.to.length > 170)) return "Description must be 50 to 170 characters";
      if (d.key === "canonical" && d.to && !/^https:\/\/madiva\.in\/([a-z0-9-]+\.html)?$/.test(d.to)) return "Canonical must be an https://madiva.in/ URL";
      return "";
    }
    function drawPrev(b) {
      var d = diffs();
      if (!d.length) { b.innerHTML = "<p>No pending changes.</p>"; return; }
      var bad = d.some(function (x) { return problem(x); });
      var noidx = d.filter(function (x) { return x.key === "index_mode"; });
      b.innerHTML = "<table><thead><tr><th>Page</th><th>Field</th><th>Now</th><th>After deploy</th><th>Check</th></tr></thead><tbody>" +
        d.map(function (x) {
          return "<tr><td>" + e(x.page) + "</td><td>" + e(x.label) + "</td><td>" + e(x.from || "(default)") + "</td><td>" + e(x.to || "(default)") + "</td><td>" + e(problem(x) || "OK") + "</td></tr>";
        }).join("") + "</tbody></table>" +
        "<h3>Effect</h3><ul>" + noidx.map(function (x) {
          return "<li>" + e(x.page) + ": meta robots becomes <b>" + (x.to === "noindex" ? "noindex,follow and the page is removed from sitemap.xml" : "index (default) and the page is listed in sitemap.xml") + "</b>. robots.txt is not changed; the page stays crawlable so Google can read this setting.</li>";
        }).join("") + "<li>Applies at the next deploy. Google updates its index only after it re-crawls the page.</li></ul>" +
        '<button id="sq_ap"' + (bad ? " disabled" : "") + ">Apply " + d.length + " change(s)</button> <button id=\"sq_cl\">Discard</button>";
      document.getElementById("sq_cl").onclick = function () { pend = {}; msg("Pending changes discarded.", true); draw(); };
      document.getElementById("sq_ap").onclick = function () {
        if (!window.confirm("Save " + d.length + " SEO change(s)? They go live at the next deploy.")) return;
        var by = {}; d.forEach(function (x) { by[x.page] = by[x.page] || { page: x.page }; by[x.page][x.key] = x.to; });
        A.rpc("seo_apply", { p_changes: Object.keys(by).map(function (k) { return by[k]; }) }, TOK).then(function (r) {
          if (r.ok) { pend = {}; msg("Saved. " + (r.body && r.body.changes) + " change(s) recorded in the audit log. They will appear on the site at the next deploy.", true); load(); }
          else msg(err(r), false);
        });
      };
    }

    function drawAudit(b) {
      b.textContent = "Loading...";
      A.rpc("seo_audit_list", {}, TOK).then(function (r) {
        if (!r.ok) { b.textContent = err(r); return; }
        var a = r.body || [];
        b.innerHTML = a.length ? "<table><thead><tr><th>When</th><th>Admin</th><th>Page</th><th>Field</th><th>From</th><th>To</th></tr></thead><tbody>" + a.map(function (x) {
          return "<tr><td>" + e(new Date(x.at).toLocaleString("en-IN")) + "</td><td>" + e(x.actor) + "</td><td>" + e(x.page) + "</td><td>" + e(x.field) + "</td><td>" + e(x.old_value) + "</td><td>" + e(x.new_value) + "</td></tr>";
        }).join("") + "</tbody></table>" : "No changes recorded yet.";
      });
    }

    function drawVerify(b) {
      b.innerHTML = "<p>Fetches the live pages from this site and checks status, robots meta, canonical (must point to itself) and sitemap membership.</p>" +
        "<p class='muted'>Last build: " + e(status.built_utc || "unknown") + " | sitemap URLs: " + e(status.sitemap_urls || "?") + " | settings source: " + e(status.overrides_source || "?") + "</p><button id='sq_v'>Run check</button><div id='sq_r'></div>";
      document.getElementById("sq_v").onclick = function () {
        var r = document.getElementById("sq_r"); r.textContent = "Checking...";
        Promise.all([fetch("../sitemap.xml?_=" + Date.now()).then(function (x) { return x.text(); }), fetch("../robots.txt?_=" + Date.now()).then(function (x) { return x.text(); })]).then(function (z) {
          var sm = z[0], rb = z[1], dis = (rb.match(/^Disallow:\s*(\S+)/gim) || []).map(function (l) { return l.replace(/^Disallow:\s*/i, ""); });
          var rows = [], i = 0;
          function next() {
            if (i >= pages.length) {
              r.innerHTML = "<p>robots.txt disallows: " + e(dis.join(", ") || "none") + " (noindex pages must NOT be disallowed, or Google cannot read the noindex).</p><table><thead><tr><th>Page</th><th>HTTP</th><th>Robots</th><th>Canonical</th><th>Sitemap</th><th>Result</th></tr></thead><tbody>" + rows.join("") + "</tbody></table>";
              return;
            }
            var p = pages[i++];
            fetch("../" + p.page + "?_=" + Date.now()).then(function (x) {
              return x.text().then(function (t) { return { s: x.status, t: t }; });
            }).then(function (x) {
              var rm = (x.t.match(/<meta name="robots" content="([^"]*)"/i) || [])[1] || "index,follow (none set)";
              var cn = (x.t.match(/<link rel="canonical" href="([^"]*)"/i) || [])[1] || "";
              var ins = (p.page === "index.html" ? /<loc>https:\/\/madiva\.in\/<\/loc>/.test(sm) : sm.indexOf("/" + p.page + "<") > -1), ni = /noindex/i.test(rm);
              var okc = !cn || cn === "https://madiva.in/" + p.page || p.page === "index.html";
              var res = x.s !== 200 ? "FAIL: status" : (ni && ins) ? "FAIL: noindex page in sitemap" : (!ni && !ins) ? "CHECK: not in sitemap" : !okc ? "CHECK: canonical elsewhere" : "OK";
              rows.push("<tr><td>" + e(p.page) + "</td><td>" + x.s + "</td><td>" + e(rm) + "</td><td>" + e(cn.replace("https://madiva.in", "")) + "</td><td>" + (ins ? "In" : "Out") + "</td><td>" + e(res) + "</td></tr>");
              next();
            }).catch(function () { rows.push("<tr><td>" + e(p.page) + "</td><td colspan=5>FAIL: not reachable</td></tr>"); next(); });
          }
          next();
        });
      };
    }

    load();
  };
})();
