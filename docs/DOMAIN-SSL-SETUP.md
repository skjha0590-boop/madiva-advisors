# Domain and SSL setup: madiva.in

Status date: 13 December 2026. Written for MADIVA ARTHNITI ADVISORS LLP.

## Result
- Official address: https://madiva.in (canonical). Hosting: GitHub Pages, repository `skjha0590-boop/madiva-advisors`, deployment by GitHub Actions workflow "Deploy to GitHub Pages".
- Before: madiva.in showed a GoDaddy parked page at /lander. After: madiva.in serves the website over HTTPS. Verified in Chrome on 13 December 2026 (page title, canonical link, sitemap and the new pages returned status 200).
- GitHub Pages: custom domain `madiva.in`, DNS check successful, Enforce HTTPS switched on.

## DNS (registrar and DNS provider: GoDaddy, nameservers ns53/ns54.domaincontrol.com)
| Type | Name | Value | TTL | Purpose |
|---|---|---|---|---|
| A | @ | 185.199.108.153 | 600 s | GitHub Pages |
| A | @ | 185.199.109.153 | 600 s | GitHub Pages |
| A | @ | 185.199.110.153 | 600 s | GitHub Pages |
| A | @ | 185.199.111.153 | 600 s | GitHub Pages |
| CNAME | www | skjha0590-boop.github.io | 1 hour | www to GitHub Pages |

Original configuration (kept for rollback): A @ = "Parked" (GoDaddy parking); CNAME www = madiva.in.

Records left unchanged: NS (2), CNAME email, CNAME secureserver1/2._domainkey (DKIM), CNAME _domainconnect, SOA, MX (smtp.secureserver.net priority 0, mailstore1.secureserver.net priority 10), TXT SPF, TXT _dmarc, SRV _autodiscover._tcp. Mail for info@madiva.in is therefore not affected.

## Rollback
1. GitHub: Settings, Pages, Custom domain, Remove.
2. GoDaddy DNS: delete the four A records, add A @ back as "Parked" (or use Domain Connect), set CNAME www to madiva.in.
3. Site returns to https://skjha0590-boop.github.io/madiva-advisors/.

## Pending and notes
- The www hostname redirects to the apex on GitHub Pages. Re-test it after DNS settles.
- The build now writes https://madiva.in into canonical links and sitemap (src/build.py).
- Submit https://madiva.in/sitemap.xml in Google Search Console after ownership is verified by the owner. Not done.
- Certificate renewal is automatic on GitHub Pages while the DNS records stay as above.
- No passwords, tokens or recovery codes are recorded in this document.
