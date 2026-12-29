"""STAGING ADDITION: Schedule a Consultation page. Submits through the EXISTING enquiry function cx_submit_contact
(same validation, spam trap and admin handling as the Contact page). No database change is needed for this version.
A request is NOT an appointment until MADIVA confirms it by phone or email."""
SB = 'https://mysdjdkgpwudrrrwdgag.supabase.co'
KEY = 'sb_publishable_gYMrkolgWK1ArIL9cNyNFA_w3Nsrao5'   # public client key, already used across the site
CATS = ['Income Tax', 'GST', 'TDS / TCS', 'ROC / MCA', 'Accounting and Bookkeeping', 'Audit Support', 'MSME / Registrations', 'Other']
def body(hero, cta):
    opts = ''.join('<option>%s</option>' % c.replace('&', '&amp;') for c in CATS)
    css = ('<style>#sc .sc-w{max-width:760px}#sc label{display:block;font-weight:600;margin:14px 0 4px;color:#0E1F3D}#sc input,#sc select,#sc textarea{width:100%;box-sizing:border-box;padding:11px 12px;border:1px solid #cfc7b0;border-radius:6px;font:inherit;background:#fff}'
           '#sc .sc-r{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:600px){#sc .sc-r{grid-template-columns:1fr}}#sc .sc-hp{position:absolute;left:-9999px;height:0;overflow:hidden}'
           '#sc .sc-note{font-size:.9rem;color:#4a5468;margin-top:14px}#sc #sc-msg{margin-top:16px;padding:14px;border-radius:6px;display:none}#sc #sc-msg.ok{display:block;background:#E7F1EA;color:#1a6b3a}#sc #sc-msg.err{display:block;background:#FBEAEA;color:#a12727}'
           '#sc .sc-alt{margin-top:22px;padding:16px;border:1px solid #E8E1CF;border-radius:6px;background:#FBF8F1}</style>')
    form = ('<section class="sec" id="sc"><div class="wrap"><div class="sc-w"><h2>Request a consultation</h2>'
      '<p>Tell us what you need and when you are free. We will confirm a slot by phone or email during office hours (Monday to Saturday, 9:00 AM to 6:00 PM). <b>Your request is not an appointment until MADIVA confirms it.</b></p>'
      '<form id="sc-f" novalidate><div class="sc-hp"><label>Leave empty<input id="sc-hp" tabindex="-1" autocomplete="off"></label></div>'
      '<label for="sc-n">Full name *</label><input id="sc-n" autocomplete="name" required>'
      '<div class="sc-r"><div><label for="sc-p">Mobile number (10 digits) *</label><input id="sc-p" inputmode="numeric" autocomplete="tel" required></div><div><label for="sc-e">Email *</label><input id="sc-e" type="email" autocomplete="email" required></div></div>'
      '<label for="sc-c">Company or firm name (optional)</label><input id="sc-c" autocomplete="organization">'
      '<label for="sc-s">Service required *</label><select id="sc-s" required><option value="">Select a service</option>' + opts + '</select>'
      '<div class="sc-r"><div><label for="sc-d">Preferred date *</label><input id="sc-d" type="date" required></div><div><label for="sc-t">Preferred time *</label><select id="sc-t" required><option value="">Select</option><option>9:00 AM to 11:00 AM</option><option>11:00 AM to 1:00 PM</option><option>2:00 PM to 4:00 PM</option><option>4:00 PM to 6:00 PM</option></select></div></div>'
      '<label for="sc-m">How would you like to meet?</label><select id="sc-mode"><option>Phone call</option><option>Video call</option><option>Visit our office</option></select>'
      '<label for="sc-x">Briefly describe your requirement * (10 to 1500 characters)</label><textarea id="sc-x" rows="5" maxlength="1500" required></textarea>'
      '<p class="sc-note">Please do not enter passwords, OTPs, PAN, Aadhaar or bank details. Your details are used only to reply to you.</p>'
      '<button class="btn gold" type="submit" id="sc-b">Send request</button><div id="sc-msg" role="status" aria-live="polite"></div></form>'
      '<div class="sc-alt"><b>Prefer to talk now?</b> Call <a href="tel:+919051234504">+91 90512 34504</a> or use WhatsApp from the button on this page, or the <a href="contact.html">Contact page</a>.</div></div></div></section>')
    js = ('<script>(function(){var U="%s",K="%s",f=document.getElementById("sc-f");if(!f)return;var t0=Date.now(),d=document.getElementById("sc-d");var n=new Date();n.setDate(n.getDate()+1);d.min=n.toISOString().slice(0,10);'
      'function $(i){return document.getElementById(i)}function show(c,t){var m=$("sc-msg");m.className=c;m.textContent=t}'
      'f.addEventListener("submit",function(e){e.preventDefault();var v=function(i){return $(i).value.trim()};'
      'if(v("sc-n").length<2)return show("err","Please enter your name.");if(v("sc-p").replace(/\\D/g,"").slice(-10).length<10)return show("err","Please enter a valid 10-digit mobile number.");'
      'if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v("sc-e")))return show("err","Please enter a valid email address.");if(!v("sc-s"))return show("err","Please select a service.");'
      'if(!v("sc-d")||v("sc-d")<d.min)return show("err","Please choose a future date.");if(!v("sc-t"))return show("err","Please choose a preferred time.");if(v("sc-x").length<10)return show("err","Please describe your requirement (at least 10 characters).");'
      'var msg="CONSULTATION REQUEST\\nPreferred date: "+v("sc-d")+"\\nPreferred time: "+v("sc-t")+"\\nMode: "+$("sc-mode").value+"\\n\\n"+v("sc-x");$("sc-b").disabled=true;show("ok","Sending...");'
      'fetch(U+"/rest/v1/rpc/cx_submit_contact",{method:"POST",headers:{apikey:K,"Content-Type":"application/json"},body:JSON.stringify({p_name:v("sc-n"),p_company:v("sc-c"),p_client_code:"",p_phone:v("sc-p"),p_email:v("sc-e"),p_category:v("sc-s"),p_subject:"Consultation request: "+v("sc-s"),p_message:msg,p_hp:v("sc-hp"),p_elapsed:Math.round((Date.now()-t0)/1000),p_ip:""})})'
      '.then(function(r){return r.text().then(function(x){var j;try{j=JSON.parse(x)}catch(_){j=null}return{ok:r.ok,j:j}})}).then(function(r){if(r.ok&&r.j&&r.j.ok){f.reset();show("ok","Thank you. We have received your request"+(r.j.ref?" (reference "+r.j.ref+")":"")+". It is not an appointment until we confirm it by phone or email.")}else{$("sc-b").disabled=false;show("err",(r.j&&r.j.message)||"We could not send your request. Please call +91 90512 34504 or use the Contact page.")}})'
      '.catch(function(){$("sc-b").disabled=false;show("err","Network error. Please call +91 90512 34504 or use the Contact page.")})})})();</script>') % (SB, KEY)
    return hero + '<main id="main">' + css + form + cta + '</main>' + js
