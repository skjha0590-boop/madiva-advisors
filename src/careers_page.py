"""STAGING ADDITION: Careers page. No vacancies are invented: it states that no openings are listed and how to send a CV."""
def body(hero, cta):
    css = '<style>#cr .cr-w{max-width:760px}#cr p{line-height:1.7;color:#243044}#cr .cr-b{border:1px solid #E8E1CF;border-radius:8px;background:#FBF8F1;padding:18px;margin-top:18px}#cr h2{color:#0E1F3D}</style>'
    return (hero + css + '<section class="sec" id="cr"><div class="wrap cr-w">'
      '<h2>Working with MADIVA</h2>'
      '<p>MADIVA advises on accounts, taxation, audit support, ROC and compliance. We welcome applications from people with training or experience in these areas.</p>'
      '<div class="cr-b"><b>Current openings</b><p>No vacancy is listed on this page at present. You may still send your CV and we will consider it when a suitable role arises. Sending a CV does not create an offer or any commitment from either side.</p></div>'
      '<div class="cr-b"><b>How to apply</b><p>Email your CV to <a href="mailto:info@madiva.in?subject=Career%20enquiry">info@madiva.in</a> with the subject "Career enquiry", stating the role you are interested in and your location (Kolkata, Bengaluru or Ranchi).</p></div>'
      '<p style="margin-top:18px"><a href="contact.html">Contact Us</a> &middot; <a href="about.html">About MADIVA</a></p>'
      '</div></section>' + cta)
