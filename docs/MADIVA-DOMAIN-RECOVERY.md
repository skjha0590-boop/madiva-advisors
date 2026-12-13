# madiva.in domain recovery

- Cause: the A record for @ pointed to GoDaddy parking ("Parked") and www pointed to madiva.in, so visitors reached the GoDaddy landing page at /lander. GitHub Pages had no custom domain configured.
- Corrective action (13 December 2026): replaced the parked record with GitHub Pages A records, pointed www to skjha0590-boop.github.io, set madiva.in as the custom domain in GitHub Pages, enabled Enforce HTTPS after the certificate was issued.
- Not changed: nameservers, forwarding, mail records, domain registration, renewal settings. Domain expiry and auto-renewal were not reviewed. Please check them in GoDaddy.
- Evidence: https://madiva.in loads the MADIVA website; canonical link is https://madiva.in/; sitemap lists madiva.in URLs only.
- Rollback: see DOMAIN-SSL-SETUP.md.
