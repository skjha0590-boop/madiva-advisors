(function () {
  "use strict";
  // MADIVA Social Publishing Hub v2: three identities, one composer, manual + approval-only publishing.
  // No passwords, tokens or secrets are handled here. Nothing is published automatically.
  var BASE = "https://mysdjdkgpwudrrrwdgag.supabase.co";
  var PK = "sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5"; // publishable (public) key, same one already shipped in admin.js
  var IDS = { sumit: "Sumit Kumar Jha", khushbu: "Khushbu Jha", madiva: "MADIVA ARTHNITI ADVISORS\u2122 LLP" };
  var IDCOL = { sumit: "#1d3a6b", khushbu: "#8a2b5c", madiva: "#17562b" };
  var IDORDER = ["sumit", "khushbu", "madiva"];
  var CATS = ["GST Updates", "Income Tax Updates", "TDS Compliance", "ROC and MCA", "Accounting and Auditing", "Business Advisory", "Professional Education", "Company Announcements", "Personal Professional Updates"];
  var LIMITS = { LinkedIn: 3000, Facebook: 63206, Instagram: 2200, X: 280, YouTube: 5000 };
  var SPEC = { LinkedIn: "Image 1200x1200 or 1200x627; video up to 10 min", Facebook: "Image 1080x1350 (4:5) or 1200x630; video MP4", Instagram: "Image 1080x1350 (4:5); Reel 1080x1920 (9:16), up to 90 s", X: "Image 1600x900; 280 characters", YouTube: "Video MP4 16:9 or Short 9:16; Community post image 1:1" };
  var LABEL = { draft: "Draft", previewed: "Pending Approval", approved: "Approved", rejected: "Rejected", scheduled: "Scheduled", delivered: "Published", pending: "Pending Approval", ready: "Manual Sharing Required", published: "Published (unverified)", verified: "Published", failed: "Failed", skipped: "Cancelled", manual_only: "Manual sharing required" };
  var COL = { verified: "#17562b", published: "#17562b", approved: "#17562b", delivered: "#17562b", ready: "#8a6d00", pending: "#8a6d00", previewed: "#8a6d00", draft: "#555", scheduled: "#8a6d00", failed: "#7a1c1c", rejected: "#7a1c1c", skipped: "#777", manual_only: "#8a6d00" };
  var DEST = {
    LinkedIn: function (a) { return a.scope === "company" && a.account_id ? "https://www.linkedin.com/company/" + a.account_id + "/admin/page-posts/published/" : "https://www.linkedin.com/feed/"; },
    Facebook: function (a) { return a.scope === "company" && a.profile_url ? a.profile_url : "https://www.facebook.com/"; },
    Instagram: function () { return "https://www.instagram.com/"; },
    X: function (a, text) { return "https://x.com/intent/post?text=" + encodeURIComponent(text); },
    YouTube: function () { return "https://studio.youtube.com/"; }
  };
  function e(t) { return String(null == t ? "" : t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function fmt(d) { return d ? new Date(d).toLocaleString("en-IN") : "never"; }
  function idOf(a) { return a.identity || (a.scope === "company" ? "madiva" : "sumit"); }

  window.socialhub = function () {
    var A = window.MADIVA_ADMIN, out = (function () { var o = document.getElementById("out"), n = o.cloneNode(false); o.parentNode.replaceChild(n, o); return n; })(), TOK = window.TOK;
    var S = { accts: [], posts: [], dels: [], media: [], audit: [], editing: null, f: { identity: "", platform: "", status: "", from: "", to: "" } };
    out.innerHTML = '<h2>Social Publishing Hub</h2>' +
      '<p class="muted">One composer for three independent identities: Sumit Kumar Jha, Khushbu Jha and MADIVA. Draft, Preview, your Approval, Manual sharing, Verify, Report. Nothing is published automatically. No platform is API-connected yet, so every destination is MANUAL SHARING REQUIRED: you get a copy-ready caption and a direct link, and a post counts as published only after you paste its link as proof. Logins, tokens and history are never mixed between identities.</p>' +
      '<div id="hb_m" role="status" style="margin:8px 0;font-weight:600"></div><div id="hb_over"></div><div id="hb_acc"></div>' +
      '<h3>Create one post</h3><div id="hb_form"></div><h3>Preview by identity and platform</h3><div id="hb_prev"></div>' +
      '<h3>Posts and approval</h3><div id="hb_posts"></div><h3>Manual sharing queue</h3><div id="hb_q"></div>' +
      '<h3>Media library</h3><div id="hb_media"></div><h3>Publishing history</h3><div id="hb_h"></div><h3>Error log</h3><div id="hb_err"></div><h3>Audit trail</h3><div id="hb_aud"></div>';
    function msg(t, ok) { var m = document.getElementById("hb_m"); m.style.color = ok ? "#17562b" : "#7a1c1c"; m.textContent = t; }
    function q(t) { return A.rest(t, TOK).then(function (r) { return r.ok && Array.isArray(r.body) ? r.body : []; }); }
    function rpc(fn, args, ok) {
      return A.rpc(fn, args, TOK).then(function (r) {
        if (r.ok) { msg(ok || "Done.", true); return load().then(function () { return r; }); }
        msg((r.body && (r.body.message || r.body.error)) || "Not permitted.", false); return r;
      });
    }
    function btn(label, id, extra) { return '<button class="btn" type="button" data-a="' + id + '" ' + (extra || "") + ' style="margin:2px">' + e(label) + "</button>"; }
    function pill(s, custom) { return '<b style="color:' + (COL[s] || "#555") + '">' + e(custom || LABEL[s] || s) + "</b>"; }
    function usable(a) { return !!a.account_name; }
    function copy(text) {
      if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text).then(function () { msg("Caption copied. Paste it on the platform.", true); }, function () { msg("Copy blocked by the browser. Select the text and copy manually.", false); });
      msg("Copy not supported here. Select the text and copy manually.", false);
    }
    function caption(p, platform, ident) {
      var base = (ident && p.identity_captions && p.identity_captions[ident]) ? p.identity_captions[ident] : p.body;
      var tags = (p.hashtags || []).map(function (h) { return "#" + String(h).replace(/^#/, ""); }).join(" ");
      var link = p.link_url ? "\n" + p.link_url : "";
      var t = base + link + (tags ? "\n\n" + tags : ""), lim = LIMITS[platform] || 3000;
      if (t.length > lim) { t = base + link; if (t.length > lim) t = t.slice(0, lim - 1) + "\u2026"; }
      return t;
    }
    var PROOF = { LinkedIn: /(^|\.)(linkedin\.com|lnkd\.in)$/, Facebook: /(^|\.)(facebook\.com|fb\.com|fb\.watch)$/, Instagram: /(^|\.)instagram\.com$/, YouTube: /(^|\.)(youtube\.com|youtu\.be)$/, X: /(^|\.)(x\.com|twitter\.com)$/ };
    function proofOk(pf, u) { var m = /^https:\/\/([a-z0-9.-]+\.[a-z]{2,})(?::\d+)?(\/|$)/i.exec(u || ""); if (!m) return false; return PROOF[pf] ? PROOF[pf].test(m[1].toLowerCase()) : true; }
    function lastOk(id) { return S.dels.filter(function (d) { return d.register_id === id && (d.status === "published" || d.status === "verified"); }).sort(function (x, y) { return new Date(y.at) - new Date(x.at); })[0]; }

    // ---------- overview + identity panels ----------
    function renderAccounts() {
      var ov = "", h = '<h3 style="margin-top:0">Identities and accounts</h3><p class="muted">Each identity owner must authorise their own accounts on the platform\'s official consent screen. Do not enter passwords or OTPs here.</p>';
      IDORDER.forEach(function (idn) {
        var rows = S.accts.filter(function (a) { return idOf(a) === idn; }), ds = S.dels.filter(function (d) { return d.identity === idn || (!d.identity && (d.scope === "company" ? "madiva" : "sumit") === idn); });
        var pend = ds.filter(function (d) { return d.status === "pending" || d.status === "ready"; }).length, fail = ds.filter(function (d) { return d.status === "failed"; }).length;
        var last = ds.filter(function (d) { return d.status === "published" || d.status === "verified"; }).sort(function (x, y) { return new Date(y.at) - new Date(x.at); })[0];
        ov += '<div style="flex:1 1 230px;min-width:230px;border:1px solid #e5dcc3;border-top:5px solid ' + IDCOL[idn] + ';border-radius:6px;padding:10px;background:#fff"><b>' + e(IDS[idn]) + '</b><div style="font-size:13px">Accounts: ' + rows.length + ' &middot; API-connected: 0</div><div style="font-size:13px">Last published: ' + e(last ? fmt(last.at) : "never") + '</div><div style="font-size:13px">Pending: ' + pend + " &middot; Failed: " + fail + "</div></div>";
        h += '<div style="border-left:6px solid ' + IDCOL[idn] + ';padding-left:10px;margin:14px 0"><h3 style="margin:0 0 6px;color:' + IDCOL[idn] + '">' + e(IDS[idn]) + "</h3>";
        if (!rows.length) { h += '<p class="muted">No accounts for this identity yet (database upgrade pending).</p></div>'; return; }
        h += '<div style="overflow:auto"><table class="tbl"><tr><th>Platform</th><th>Account name</th><th>Profile URL (editable)</th><th>Authorisation</th><th>Token expiry</th><th>Last successful post</th><th>Actions</th></tr>';
        rows.forEach(function (a) {
          var lo = lastOk(a.id);
          h += "<tr><td>" + e(a.platform) + '</td><td><input data-n="' + a.id + '" value="' + e(a.account_name || "") + '" style="width:140px" aria-label="Account name"></td><td><input data-u="' + a.id + '" value="' + e(a.profile_url || "") + '" style="width:220px" placeholder="https://..." aria-label="Profile URL"></td>' +
            "<td>" + pill("manual_only", "MANUAL SHARING REQUIRED") + "<br><span class=\"muted\">" + e(a.api_status) + " / " + e(a.publishing_permission) + "</span></td><td>" + e(a.token_expiry || "n/a") + "</td><td>" + e(lo ? fmt(lo.at) : (a.last_publish_date ? a.last_publish_date : "never")) + "</td><td>" +
            btn("Save", "acc_save:" + a.id) + btn("Test", "acc_test:" + a.id) + btn("Connect", "acc_conn:" + a.id) + btn("Reconnect", "acc_conn:" + a.id) + btn("Disconnect", "acc_disc:" + a.id) + btn("Permissions", "acc_perm:" + a.id) + btn("History", "acc_hist:" + a.id) + "</td></tr>";
        });
        h += "</table></div></div>";
      });
      document.getElementById("hb_over").innerHTML = '<div style="display:flex;flex-wrap:wrap;gap:10px;margin:10px 0">' + ov + "</div>";
      document.getElementById("hb_acc").innerHTML = h + '<div id="hb_acc_note" class="muted" style="margin:6px 0"></div>';
    }

    // ---------- composer ----------
    function renderForm() {
      var p = S.editing || { title: "", body: "", hashtags: [], link_url: "", media: [], tax_sensitive: false, categories: [], identity_captions: {} };
      var chosen = {}; (p._targets || []).forEach(function (i) { chosen[i] = true; });
      var presets = [["sumit", "Sumit"], ["khushbu", "Khushbu"], ["madiva", "MADIVA"], ["sumit+khushbu", "Sumit + Khushbu"], ["sumit+madiva", "Sumit + MADIVA"], ["khushbu+madiva", "Khushbu + MADIVA"], ["all", "All three"], ["none", "Select individual accounts"]];
      var tgt = IDORDER.map(function (idn) {
        return '<div style="margin:4px 0;border-left:4px solid ' + IDCOL[idn] + ';padding-left:8px"><b>' + e(IDS[idn]) + "</b>: " + S.accts.filter(function (a) { return idOf(a) === idn; }).map(function (a) {
          return '<label style="margin-right:10px;' + (usable(a) ? "" : "opacity:.5") + '"><input type="checkbox" style="width:auto" data-t="' + a.id + '" data-id="' + idn + '" ' + (chosen[a.id] ? "checked " : "") + (usable(a) ? "" : "disabled ") + ">" + e(a.platform) + (usable(a) ? "" : " (add account name)") + "</label>";
        }).join("") + "</div>";
      }).join("");
      var cats = CATS.map(function (c) { return '<label style="display:inline-block;margin:0 10px 4px 0;white-space:nowrap"><input type="checkbox" style="width:auto" data-c="' + e(c) + '" ' + ((p.categories || []).indexOf(c) >= 0 ? "checked" : "") + ">" + e(c) + "</label>"; }).join("");
      var med = S.media.length ? S.media.map(function (m) { var v = m.name; return '<label style="display:inline-block;margin:0 10px 4px 0;white-space:nowrap"><input type="checkbox" style="width:auto" data-md="' + e(v) + '" ' + ((p.media || []).indexOf(v) >= 0 ? "checked" : "") + ">" + e(m.name) + " (" + e(m.kind) + ")</label>"; }).join("") : '<span class="muted">No library items yet. Add them in the Media library below.</span>';
      var caps = ["sumit", "khushbu"].map(function (idn) { return '<label>Separate caption for ' + e(IDS[idn]) + ' (optional, only if you want it different)<br><textarea data-cap="' + idn + '" rows="3" style="width:100%">' + e((p.identity_captions || {})[idn] || "") + "</textarea></label>"; }).join("<br>");
      document.getElementById("hb_form").innerHTML = '<div style="max-width:800px">' +
        '<label>Title (internal)<br><input id="hb_title" style="width:100%" value="' + e(p.title) + '"></label><br>' +
        '<label>Post text (written once; company and default caption)<br><textarea id="hb_body" rows="7" style="width:100%">' + e(p.body) + "</textarea></label><br>" +
        '<label>Hashtags (space or comma separated)<br><input id="hb_tags" style="width:100%" value="' + e((p.hashtags || []).join(" ")) + '"></label><br>' +
        '<label>Website link (optional)<br><input id="hb_link" style="width:100%" value="' + e(p.link_url || "") + '" placeholder="https://madiva.in"></label>' +
        '<div style="margin:8px 0"><b>Categories:</b> ' + cats + '</div><div style="margin:8px 0"><b>Media from library:</b> ' + med + "</div>" +
        '<label><input type="checkbox" style="width:auto" id="hb_tax" ' + (p.tax_sensitive ? "checked" : "") + "> Tax, GST or legal post (always needs your approval; verify law and source before approving)</label>" +
        '<details style="margin:8px 0"><summary>Separate personal captions (optional)</summary>' + caps + "</details>" +
        '<div style="margin:8px 0"><b>Send to:</b> ' + presets.map(function (x) { return btn(x[1], "pre:" + x[0]); }).join("") + "</div>" + tgt +
        '<div style="margin-top:8px">' + btn("Save draft", "save") + btn("Preview", "preview") + (S.editing && S.editing.id ? btn("New post", "newpost") : "") + "</div></div>";
    }
    function formData() {
      var tags = document.getElementById("hb_tags").value.split(/[\s,]+/).map(function (x) { return x.replace(/^#/, "").trim(); }).filter(Boolean);
      var t = [], ids = {}; document.querySelectorAll("#hb_form input[data-t]:checked").forEach(function (c) { t.push(parseInt(c.getAttribute("data-t"), 10)); ids[c.getAttribute("data-id")] = 1; });
      var cats = []; document.querySelectorAll("#hb_form input[data-c]:checked").forEach(function (c) { cats.push(c.getAttribute("data-c")); });
      var med = []; document.querySelectorAll("#hb_form input[data-md]:checked").forEach(function (c) { med.push(c.getAttribute("data-md")); });
      var caps = {}; document.querySelectorAll("#hb_form textarea[data-cap]").forEach(function (c) { if (c.value.trim() && ids[c.getAttribute("data-cap")]) caps[c.getAttribute("data-cap")] = c.value.trim(); });
      var o = { title: document.getElementById("hb_title").value.trim(), body: document.getElementById("hb_body").value.trim(), hashtags: tags, link_url: document.getElementById("hb_link").value.trim(), media: med, tax_sensitive: document.getElementById("hb_tax").checked, categories: cats, identities: Object.keys(ids), identity_captions: caps, targets: t };
      if (S.editing && S.editing.id) o.id = S.editing.id;
      return o;
    }
    function renderPreview(p, targets) {
      var box = document.getElementById("hb_prev");
      if (!p || !targets.length) { box.innerHTML = '<p class="muted">Select identities and accounts, then press Preview.</p>'; return; }
      var h = "";
      IDORDER.forEach(function (idn) {
        var ts = targets.filter(function (a) { return idOf(a) === idn; }); if (!ts.length) return;
        h += '<h4 style="color:' + IDCOL[idn] + ';margin:8px 0 2px">' + e(IDS[idn]) + "</h4>";
        ts.forEach(function (a) {
          var tx = caption(p, a.platform, idn), lim = LIMITS[a.platform] || 3000, base = (p.identity_captions && p.identity_captions[idn]) || p.body, over = (base + (p.link_url ? "\n" + p.link_url : "")).length > lim;
          h += '<div style="border:1px solid #e5dcc3;border-left:5px solid ' + IDCOL[idn] + ';border-radius:6px;padding:8px;margin:6px 0;background:#fff"><b>' + e(a.platform) + " \u2013 " + e(a.account_name) + '</b> <span class="muted">' + tx.length + "/" + lim + " &middot; " + e(SPEC[a.platform] || "") + "</span>" + (over ? ' <b style="color:#7a1c1c">Longer than the platform limit; it will be shortened. Edit before approving.</b>' : "") + '<pre style="white-space:pre-wrap;margin:4px 0">' + e(tx) + "</pre></div>";
        });
      });
      if (p.media && p.media.length) h += '<p class="muted">Media: ' + e(p.media.join(", ")) + ". Originals are used unchanged.</p>";
      if (p.categories && p.categories.length) h += '<p class="muted">Categories: ' + e(p.categories.join(", ")) + "</p>";
      box.innerHTML = h;
    }

    // ---------- posts + approval ----------
    function renderPosts() {
      if (!S.posts.length) { document.getElementById("hb_posts").innerHTML = '<p class="muted">No posts yet.</p>'; return; }
      document.getElementById("hb_posts").innerHTML = '<div style="overflow:auto"><table class="tbl"><tr><th>#</th><th>Title</th><th>Status</th><th>Destinations (tick to approve individually)</th><th>Actions</th></tr>' + S.posts.map(function (p) {
        var ds = S.dels.filter(function (d) { return d.post_id === p.id && d.status !== "skipped"; }), open = ["previewed", "scheduled", "approved"].indexOf(p.status) >= 0;
        var list = ds.map(function (d) { var can = open && d.status === "pending"; return '<label style="display:block;white-space:nowrap">' + (can ? '<input type="checkbox" style="width:auto" data-ap="' + p.id + '" value="' + d.id + '"> ' : "") + e(d.platform) + " \u2013 " + e(d.account_name) + ' <span class="muted">(' + e(IDS[d.identity || (d.scope === "company" ? "madiva" : "sumit")]) + ")</span> " + pill(d.status) + "</label>"; }).join("");
        var act = "";
        if (["draft", "previewed", "rejected", "scheduled"].indexOf(p.status) >= 0) act += btn("Edit", "edit:" + p.id);
        if (p.status === "draft") act += btn("Preview", "ppre:" + p.id);
        if (p.status === "previewed" || p.status === "scheduled" || (p.status === "approved" && ds.some(function (d) { return d.status === "pending"; }))) act += btn("Approve all", "appr:" + p.id) + btn("Approve ticked", "apps:" + p.id);
        if (p.status === "previewed" || p.status === "scheduled") act += btn("Schedule reminder", "sched:" + p.id) + btn("Reject", "rej:" + p.id);
        if (ds.some(function (d) { return ["pending", "ready", "failed"].indexOf(d.status) >= 0; })) act += btn("Cancel pending", "canc:" + p.id);
        return "<tr><td>" + p.id + "</td><td>" + e(p.title) + (p.tax_sensitive ? " <b>(tax/legal)</b>" : "") + (p.categories && p.categories.length ? '<br><span class="muted">' + e(p.categories.join(", ")) + "</span>" : "") + "</td><td>" + pill(p.status) + (p.scheduled_for ? "<br>" + fmt(p.scheduled_for) : "") + (p.rejected_reason ? "<br>" + e(p.rejected_reason) : "") + "</td><td>" + list + "</td><td>" + act + "</td></tr>";
      }).join("") + "</table></div>";
    }

    function renderQueue() {
      var h = "";
      S.posts.forEach(function (p) {
        var ds = S.dels.filter(function (d) { return d.post_id === p.id && ["ready", "published", "verified", "failed"].indexOf(d.status) >= 0; });
        if (!ds.length) return;
        h += '<div style="border:1px solid #e5dcc3;border-radius:6px;padding:8px;margin:8px 0;background:#fff"><b>#' + p.id + " " + e(p.title) + "</b> " + pill(p.status) + '<div style="overflow:auto"><table class="tbl"><tr><th>Identity / destination</th><th>Status</th><th>Step 1: open and paste</th><th>Step 2: proof link</th><th>Result</th></tr>';
        ds.forEach(function (d) {
          var idn = d.identity || (d.scope === "company" ? "madiva" : "sumit"), a = S.accts.filter(function (x) { return x.id === d.register_id; })[0] || { scope: d.scope, platform: d.platform }, tx = caption(p, d.platform, idn), done = d.status === "published" || d.status === "verified";
          h += '<tr><td style="border-left:4px solid ' + IDCOL[idn] + '">' + e(IDS[idn]) + "<br>" + e(d.platform) + " \u2013 " + e(d.account_name) + "</td><td>" + pill(d.status) + (d.attempt ? " (attempts " + d.attempt + ")" : "") + "</td><td>" +
            btn("Copy caption", "cp:" + d.id) + btn("Copy post content", "cpt:" + d.id) + (a.profile_url ? '<a class="btn" target="_blank" rel="noopener" href="' + e(a.profile_url) + '" style="margin:2px">Open account profile</a>' : "") + '<a class="btn" target="_blank" rel="noopener" href="' + e((DEST[d.platform] || function () { return "https://www.google.com/"; })(a, tx)) + '" style="margin:2px">Publish now (opens platform)</a></td><td>' +
            (d.status === "verified" ? e(d.published_url) : '<input data-pu="' + d.id + '" value="' + e(d.published_url || "") + '" placeholder="Paste the live post link" style="width:200px">') + "</td><td>" +
            (d.status === "verified" ? "Verified" : done ? btn("Mark verified", "ver:" + d.id) : btn("I posted it", "pub:" + d.id) + btn("Mark failed", "fail:" + d.id)) + (d.status === "failed" ? btn("Retry", "retry:" + d.id) : "") + (d.error ? '<div style="color:#7a1c1c">' + e(d.error) + "</div>" : "") + "</td></tr>";
        });
        h += "</table></div></div>";
      });
      document.getElementById("hb_q").innerHTML = h || '<p class="muted">Nothing approved yet. Approved destinations appear here with their manual sharing steps.</p>';
    }

    // ---------- media library ----------
    function signUrl(path) {
      return fetch(BASE + "/storage/v1/object/sign/hub-media/" + encodeURI(path), { method: "POST", headers: { apikey: PK, Authorization: "Bearer " + TOK, "Content-Type": "application/json" }, body: JSON.stringify({ expiresIn: 600 }) }).then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); }).then(function (j) { return BASE + "/storage/v1" + j.signedURL; });
    }
    function renderMedia() {
      var rows = S.media.map(function (m) {
        var prev = "";
        if (m.storage_path) { var vid = /\.mp4$/i.test(m.storage_path); prev = vid ? '<video data-sp="' + e(m.storage_path) + '" controls preload="metadata" style="max-width:160px;max-height:110px"></video>' : '<img data-sp="' + e(m.storage_path) + '" alt="' + e(m.name) + '" style="max-width:120px;max-height:90px">'; }
        return "<tr><td>" + e(m.name) + "</td><td>" + e(m.kind) + "</td><td>" + e(m.identity ? IDS[m.identity] : "Shared") + "</td><td>" + prev + (m.external_url ? ' <a target="_blank" rel="noopener" href="' + e(m.external_url) + '">link</a>' : "") + "</td><td>" + fmt(m.created_at) + "</td><td>" + btn("Delete", "mddel:" + m.id) + "</td></tr>";
      }).join("");
      document.getElementById("hb_media").innerHTML = '<p class="muted">Originals are stored and used unchanged. The Hub never edits Sumit\'s or Khushbu\'s photographs, faces or voices, and keeps the MADIVA logo as supplied. Allowed: PNG, JPG, JPEG (up to 20 MB each) and MP4 (up to 50 MB). Several files can be added together.</p>' +
        (S.media.length ? '<div style="overflow:auto"><table class="tbl"><tr><th>Name</th><th>Type</th><th>Identity</th><th>File</th><th>Added</th><th>Admin</th></tr>' + rows + "</table></div>" : '<p class="muted">No media yet.</p>') +
        '<div style="margin-top:8px"><input id="md_name" placeholder="Name (optional for files)" style="width:170px"> <select id="md_kind"><option value="">Type: auto</option><option>image</option><option>video</option><option>logo</option><option>poster</option><option>graphic</option><option>reel</option><option>other</option></select> <select id="md_id"><option value="">Shared</option><option value="sumit">Sumit</option><option value="khushbu">Khushbu</option><option value="madiva">MADIVA</option></select> <input id="md_url" placeholder="Link (optional)" style="width:200px"> <input id="md_file" type="file" multiple accept=".png,.jpg,.jpeg,.mp4,image/png,image/jpeg,video/mp4"> ' + btn("Upload and add to library", "mdadd") + '<div id="md_prog" role="status" class="muted" style="margin-top:6px"></div></div>';
      Array.prototype.forEach.call(document.querySelectorAll("#hb_media [data-sp]"), function (el) { signUrl(el.getAttribute("data-sp")).then(function (u) { el.src = u; }, function () { el.alt = "Preview unavailable"; }); });
    }
    function uploadOne(file, path, onp) {
      return new Promise(function (res, rej) {
        var x = new XMLHttpRequest(); x.open("POST", BASE + "/storage/v1/object/hub-media/" + path);
        x.setRequestHeader("apikey", PK); x.setRequestHeader("Authorization", "Bearer " + TOK); x.setRequestHeader("Content-Type", file.type);
        x.upload.onprogress = function (ev) { if (ev.lengthComputable) onp(Math.round(ev.loaded * 100 / ev.total)); };
        x.onload = function () { x.status >= 200 && x.status < 300 ? res() : rej("storage error " + x.status); };
        x.onerror = function () { rej("network error"); }; x.send(file);
      });
    }
    function verifyStored(path, size) {
      return signUrl(path).then(function (u) { return fetch(u, { method: "HEAD" }); }).then(function (r) { var n = parseInt(r.headers.get("content-length") || "-1", 10); if (!r.ok || (n >= 0 && n !== size)) return Promise.reject("stored file could not be read back"); });
    }
    function addFiles() {
      var nm = document.getElementById("md_name").value.trim(), kd = document.getElementById("md_kind").value, idn = document.getElementById("md_id").value, ur = document.getElementById("md_url").value.trim(), files = Array.prototype.slice.call(document.getElementById("md_file").files), prog = document.getElementById("md_prog");
      if (ur && !/^https:\/\//i.test(ur)) { msg("The link must start with https://", false); return; }
      if (!files.length) { if (!nm) { msg("Give the media a name, or choose files.", false); return; } rpc("sm_hub_add_media", { p_name: nm, p_kind: kd || "image", p_identity: idn, p_path: "", p_url: ur }, "Added to the media library."); return; }
      var ok = 0, bad = [], chain = Promise.resolve();
      files.forEach(function (fl) {
        chain = chain.then(function () {
          var ext = (fl.name.split(".").pop() || "").toLowerCase(), isV = ext === "mp4", okT = ["png", "jpg", "jpeg", "mp4"].indexOf(ext) >= 0 && (isV ? fl.type === "video/mp4" : (fl.type === "image/png" || fl.type === "image/jpeg"));
          if (!okT) { bad.push(fl.name + ": type not allowed (use PNG, JPG, JPEG or MP4)"); return; }
          if (!fl.size) { bad.push(fl.name + ": file is empty"); return; }
          if (fl.size > (isV ? 50 : 20) * 1024 * 1024) { bad.push(fl.name + ": larger than " + (isV ? 50 : 20) + " MB"); return; }
          var path = Date.now() + "_" + Math.floor(Math.random() * 1e6) + "_" + fl.name.replace(/[^A-Za-z0-9._-]/g, "_");
          prog.textContent = "Uploading " + fl.name + " 0%";
          return uploadOne(fl, path, function (p) { prog.textContent = "Uploading " + fl.name + " " + p + "%"; })
            .then(function () { return verifyStored(path, fl.size); })
            .then(function () { return A.rpc("sm_hub_add_media", { p_name: (files.length === 1 && nm) ? nm : fl.name, p_kind: kd || (isV ? "video" : "image"), p_identity: idn, p_path: path, p_url: ur }, TOK); })
            .then(function (r) { if (r.ok) ok++; else bad.push(fl.name + ": stored but not added (" + ((r.body && r.body.message) || "not permitted") + ")"); }, function (er) { bad.push(fl.name + ": " + er); });
        });
      });
      chain.then(function () { prog.textContent = ""; return load(); }).then(function () { msg((ok ? ok + " file(s) uploaded, read back and added. " : "No file was added. ") + (bad.length ? "Problems: " + bad.join("; ") : ""), !bad.length && ok > 0); });
    }

    // ---------- history / reports ----------
    function renderHistory() {
      var f = S.f, ds = S.dels.filter(function (d) { return d.status !== "skipped" || true; }).filter(function (d) {
        var idn = d.identity || (d.scope === "company" ? "madiva" : "sumit");
        return (!f.identity || f.identity === idn) && (!f.platform || f.platform === d.platform) && (!f.status || f.status === d.status) && (!f.from || new Date(d.at) >= new Date(f.from)) && (!f.to || new Date(d.at) <= new Date(f.to + "T23:59:59"));
      });
      var opt = function (arr, v) { return arr.map(function (x) { return '<option value="' + e(x[0]) + '" ' + (v === x[0] ? "selected" : "") + ">" + e(x[1]) + "</option>"; }).join(""); };
      var bar = '<div style="margin:6px 0">Filter: <select data-f="identity"><option value="">All identities</option>' + opt(IDORDER.map(function (i) { return [i, IDS[i]]; }), f.identity) + '</select> <select data-f="platform"><option value="">All platforms</option>' + opt(Object.keys(LIMITS).map(function (x) { return [x, x]; }), f.platform) + '</select> <select data-f="status"><option value="">All statuses</option>' + opt(["pending", "ready", "published", "verified", "failed", "skipped"].map(function (x) { return [x, LABEL[x]]; }), f.status) + '</select> From <input type="date" data-f="from" value="' + e(f.from) + '"> To <input type="date" data-f="to" value="' + e(f.to) + '"> ' + btn("Download report (CSV)", "csv") + "</div>";
      document.getElementById("hb_h").innerHTML = bar + (ds.length ? '<div style="overflow:auto"><table class="tbl"><tr><th>When</th><th>Post</th><th>Identity</th><th>Platform / account</th><th>Status</th><th>Published URL</th><th>Error</th></tr>' + ds.slice(0, 150).map(function (d) {
        var idn = d.identity || (d.scope === "company" ? "madiva" : "sumit");
        return "<tr><td>" + fmt(d.at) + "</td><td>#" + d.post_id + "</td><td>" + e(IDS[idn]) + "</td><td>" + e(d.platform) + " \u2013 " + e(d.account_name) + "</td><td>" + pill(d.status) + "</td><td>" + (d.published_url ? '<a target="_blank" rel="noopener" href="' + e(d.published_url) + '">open</a>' : "") + "</td><td>" + e(d.error || "") + "</td></tr>";
      }).join("") + "</table></div>" : '<p class="muted">No records match.</p>');
      var er = S.dels.filter(function (d) { return d.status === "failed" || (d.error && d.status !== "skipped"); });
      document.getElementById("hb_err").innerHTML = er.length ? '<div style="overflow:auto"><table class="tbl"><tr><th>When</th><th>Post</th><th>Account</th><th>Error</th><th>Attempts</th></tr>' + er.map(function (d) { return "<tr><td>" + fmt(d.at) + "</td><td>#" + d.post_id + "</td><td>" + e(d.platform) + " \u2013 " + e(d.account_name) + "</td><td>" + e(d.error || "failed") + "</td><td>" + d.attempt + "</td></tr>"; }).join("") + "</table></div>" : '<p class="muted">No errors recorded.</p>';
      var au = S.audit.filter(function (x) { return /^hub_/.test(x.action); }).slice(0, 50);
      document.getElementById("hb_aud").innerHTML = au.length ? '<div style="overflow:auto"><table class="tbl"><tr><th>When</th><th>Action</th><th>Detail</th></tr>' + au.map(function (x) { return "<tr><td>" + fmt(x.at) + "</td><td>" + e(x.action) + "</td><td>" + e(x.detail) + "</td></tr>"; }).join("") + "</table></div>" : '<p class="muted">No hub activity yet.</p>';
    }
    function csv() {
      var f = S.f, pad = function (n) { return (n < 10 ? "0" : "") + n; };
      var dt = function (x) { if (!x) return ""; var d = new Date(x); if (isNaN(d)) return ""; return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()) + " " + pad(d.getHours()) + ":" + pad(d.getMinutes()); };
      var safe = function (c) { c = String(c == null ? "" : c); if (/^[=+\-@\t\r]/.test(c)) c = "'" + c; return '"' + c.replace(/"/g, '""') + '"'; };
      var rows = [["Post ID", "Post Date", "Identity", "Account Name", "Platform", "Caption", "Approval Status", "Publishing Status", "Published URL", "Manual Sharing Status", "Error Details"]];
      S.dels.filter(function (d) {
        var idn = d.identity || (d.scope === "company" ? "madiva" : "sumit");
        return (!f.identity || f.identity === idn) && (!f.platform || f.platform === d.platform) && (!f.status || f.status === d.status) && (!f.from || new Date(d.at) >= new Date(f.from)) && (!f.to || new Date(d.at) <= new Date(f.to + "T23:59:59"));
      }).forEach(function (d) {
        var p = postById(d.post_id) || {}, idn = d.identity || (d.scope === "company" ? "madiva" : "sumit");
        var appr = d.status === "skipped" ? "Cancelled" : d.status === "pending" ? (p.status === "rejected" ? "Rejected" : "Pending approval") : "Approved";
        var pubs = d.status === "verified" ? "Verified" : d.status === "published" ? "Published (unverified)" : d.status === "failed" ? "Failed" : "Not published";
        var ms = { pending: "Not started (awaiting approval)", ready: "Manual sharing pending", published: "Posted by admin, awaiting verification", verified: "Verified with proof link", failed: "Failed", skipped: "Cancelled" }[d.status] || d.status;
        rows.push([d.post_id, dt(p.created_at), IDS[idn], d.account_name || "", d.platform, p.id ? caption(p, d.platform, idn) : "", appr, pubs, d.published_url || "", ms, d.error || ""]);
      });
      var txt = "\uFEFF" + rows.map(function (r, n) { return r.map(function (c) { return n === 0 ? '"' + c + '"' : safe(c); }).join(","); }).join("\r\n") + "\r\n";
      var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([txt], { type: "text/csv;charset=utf-8" })); a.download = "social-hub-report.csv"; document.body.appendChild(a); a.click(); a.remove();
      msg(rows.length > 1 ? "CSV downloaded (" + (rows.length - 1) + " rows)." : "CSV downloaded (headers only: no records match).", true);
    }

    function load() {
      return Promise.all([q("sm_account_register?select=*&order=id"), q("sm_hub_post?select=*&order=id.desc&limit=50"), q("sm_hub_delivery?select=*&order=id.desc&limit=500"), q("sm_hub_media?select=*&order=id.desc&limit=100"), q("sm_audit_log?select=*&order=at.desc&limit=100")]).then(function (a) {
        S.accts = a[0]; S.posts = a[1]; S.dels = a[2]; S.media = a[3]; S.audit = a[4];
        if (!S.accts.length) msg("Could not load accounts. Sign in again as an administrator.", false);
        renderAccounts(); renderForm(); renderPosts(); renderQueue(); renderMedia(); renderHistory();
      });
    }
    function targetsOf(pid) { var ids = S.dels.filter(function (d) { return d.post_id === pid && d.status !== "skipped"; }).map(function (d) { return d.register_id; }); return S.accts.filter(function (a) { return ids.indexOf(a.id) >= 0; }); }
    function postById(id) { return S.posts.filter(function (x) { return x.id === id; })[0]; }

    out.addEventListener("change", function (ev) { var f = ev.target.getAttribute && ev.target.getAttribute("data-f"); if (f) { S.f[f] = ev.target.value; renderHistory(); } });
    out.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-a]"); if (!b) return;
      var a = b.getAttribute("data-a").split(":"), k = a[0], id = parseInt(a[1], 10);
      if (k === "acc_save") {
        var n = out.querySelector('input[data-n="' + id + '"]').value.trim(), u = out.querySelector('input[data-u="' + id + '"]').value.trim();
        if (u && !/^https:\/\//i.test(u)) { msg("The profile URL must start with https://", false); return; }
        rpc("sm_hub_update_account", { p_id: id, p_name: n, p_url: u }, "Account saved.");
      } else if (k.indexOf("acc_") === 0) {
        var ac = S.accts.filter(function (x) { return x.id === id; })[0], note = document.getElementById("hb_acc_note"), who = IDS[idOf(ac)] + " / " + ac.platform;
        if (k === "acc_test") { var is = []; if (!ac.account_name) is.push("no account name"); if (!ac.profile_url) is.push("no profile URL"); note.textContent = who + ": " + (is.length ? "incomplete (" + is.join(", ") + ")" : "details complete") + ". Live API test is not possible until the account owner authorises this app."; if (ac.profile_url) window.open(ac.profile_url, "_blank", "noopener"); }
        else if (k === "acc_conn") note.textContent = who + ": official OAuth authorisation is not set up yet (" + ac.api_status + "). It needs the account owner to sign in on the platform's own consent screen and the platform app to be approved; no passwords or OTPs are entered here. This account is NOT marked connected. Use manual sharing.";
        else if (k === "acc_disc") note.textContent = who + ": no API token is stored, so there is nothing to disconnect. To stop using this account, leave it unticked when creating a post.";
        else if (k === "acc_perm") note.textContent = who + " permission audit: API status = " + ac.api_status + "; publishing permission = " + ac.publishing_permission + "; auto-publish = " + (ac.auto_publish || "off") + "; token expiry = " + (ac.token_expiry || "n/a") + ".";
        else if (k === "acc_hist") { var hs = S.dels.filter(function (d) { return d.register_id === id && d.status !== "skipped"; }); note.textContent = hs.length ? who + ": " + hs.map(function (d) { return "#" + d.post_id + " " + (LABEL[d.status] || d.status) + " " + fmt(d.at); }).join(" | ") : who + ": no hub posts yet."; }
      } else if (k === "pre") {
        var want = a[1] === "all" ? IDORDER : a[1] === "none" ? [] : a[1].split("+");
        document.querySelectorAll("#hb_form input[data-t]").forEach(function (c) { c.checked = !c.disabled && want.indexOf(c.getAttribute("data-id")) >= 0; });
      } else if (k === "newpost") { S.editing = null; renderForm(); renderPreview(null, []);
      } else if (k === "save" || k === "preview") {
        var f = formData();
        if (!f.title || !f.body) { msg("Title and post text are required.", false); return; }
        if (!f.targets.length) { msg("Select at least one account.", false); return; }
        rpc("sm_hub_save_post", { p: f }, "Draft saved.").then(function (r) {
          if (!r || !r.ok) return; var pid = typeof r.body === "number" ? r.body : parseInt(r.body, 10); S.editing = null;
          if (k === "preview") rpc("sm_hub_set_status", { p_id: pid, p_action: "preview" }, "Preview ready. Review each identity below, then approve.").then(function () { renderPreview(postById(pid), targetsOf(pid)); });
        });
      } else if (k === "ppre") { rpc("sm_hub_set_status", { p_id: id, p_action: "preview" }, "Preview ready.").then(function () { renderPreview(postById(id), targetsOf(id)); });
      } else if (k === "edit") {
        var p = postById(id);
        S.editing = { id: p.id, title: p.title, body: p.body, hashtags: p.hashtags || [], link_url: p.link_url, media: p.media || [], tax_sensitive: p.tax_sensitive, categories: p.categories || [], identity_captions: p.identity_captions || {}, _targets: targetsOf(id).map(function (x) { return x.id; }) };
        renderForm(); msg("Editing post #" + id + ". Saving returns it to Draft; it needs a new preview and approval.", true); window.scrollTo(0, 0);
      } else if (k === "appr") {
        var pp = postById(id); renderPreview(pp, targetsOf(id));
        if (window.confirm("Approve post #" + id + " for ALL its destinations? Nothing is published automatically; each destination still needs manual sharing and proof." + (pp.tax_sensitive ? "\n\nTax/GST/legal post: confirm the law and source are verified." : ""))) { if (pp.status === "approved") { var pend = S.dels.filter(function (d) { return d.post_id === id && d.status === "pending"; }).map(function (d) { return d.id; }); rpc("sm_hub_approve_some", { p_post: id, p_ids: pend }, "Remaining destinations approved."); } else rpc("sm_hub_set_status", { p_id: id, p_action: "approve" }, "Approved. Use the manual sharing queue."); }
      } else if (k === "apps") {
        var ids = []; out.querySelectorAll('input[data-ap="' + id + '"]:checked').forEach(function (c) { ids.push(parseInt(c.value, 10)); });
        if (!ids.length) { msg("Tick at least one destination to approve.", false); return; }
        if (window.confirm("Approve " + ids.length + " selected destination(s) of post #" + id + "? Others stay pending.")) rpc("sm_hub_approve_some", { p_post: id, p_ids: ids }, "Selected destinations approved.");
      } else if (k === "canc") {
        if (window.confirm("Cancel all pending destinations of post #" + id + "? Published ones are not affected.")) rpc("sm_hub_cancel", { p_post: id }, "Pending destinations cancelled.");
      } else if (k === "rej") { var r = window.prompt("Reason for rejection (optional)", ""); if (r !== null) rpc("sm_hub_set_status", { p_id: id, p_action: "reject", p_reason: r }, "Post rejected.");
      } else if (k === "sched") {
        var w = window.prompt("Reminder date and time, e.g. 2026-12-20 09:00 (IST). This only sets a reminder; it does not publish.", "");
        if (w) { var iso = w.replace(" ", "T") + ":00+05:30"; if (isNaN(new Date(iso))) { msg("Date not understood.", false); return; } rpc("sm_hub_set_status", { p_id: id, p_action: "schedule", p_reason: iso }, "Reminder saved. Approve when ready; nothing is auto-published."); }
      } else if (k === "cpt") { var d2 = S.dels.filter(function (x) { return x.id === id; })[0]; copy(postById(d2.post_id).body);
      } else if (k === "cp") { var d = S.dels.filter(function (x) { return x.id === id; })[0]; copy(caption(postById(d.post_id), d.platform, d.identity || (d.scope === "company" ? "madiva" : "sumit")));
      } else if (k === "pub" || k === "ver") {
        var inp = out.querySelector('input[data-pu="' + id + '"]'), url = inp ? inp.value.trim() : "";
        var dd0 = S.dels.filter(function (x) { return x.id === id; })[0] || {}; if (!proofOk(dd0.platform, url)) { msg("Proof must be a valid https link on " + dd0.platform + ". Paste the live post link.", false); return; }
        rpc("sm_hub_mark_delivery", { p_id: id, p_status: k === "pub" ? "published" : "verified", p_url: url }, k === "pub" ? "Marked published. Open the link to confirm, then Mark verified." : "Verified.");
      } else if (k === "fail") { var er = window.prompt("What went wrong?", ""); if (er !== null) rpc("sm_hub_mark_delivery", { p_id: id, p_status: "failed", p_error: er || "Failed" }, "Marked failed. Use Retry after fixing.");
      } else if (k === "retry") { rpc("sm_hub_mark_delivery", { p_id: id, p_status: "ready" }, "Ready to try again.");
      } else if (k === "csv") { csv();
      } else if (k === "mdadd") { addFiles();
      } else if (k === "mddel") {
        var mm = S.media.filter(function (x) { return x.id === id; })[0] || {};
        if (!window.confirm("Delete media \"" + (mm.name || id) + "\"? Posts that already used it are not changed.")) return;
        A.rpc("sm_hub_delete_media", { p_id: id }, TOK).then(function (r) {
          if (!r.ok) { msg((r.body && (r.body.message || r.body.error)) || "Not permitted. Only an administrator can delete media.", false); return; }
          var pth = typeof r.body === "string" ? r.body : ""; if (!pth) { msg("Media removed.", true); return load(); }
          return fetch(BASE + "/storage/v1/object/hub-media/" + encodeURI(pth), { method: "DELETE", headers: { apikey: PK, Authorization: "Bearer " + TOK } }).then(function (d) { msg(d.ok ? "Media deleted." : "Removed from the library, but the stored file could not be deleted (" + d.status + ").", d.ok); return load(); });
        });
      }
    });
    msg("Loading\u2026", true);
    load().then(function () { if (S.accts.length) msg("Ready. Nothing publishes without your approval.", true); renderPreview(null, []); });
  };
})();
