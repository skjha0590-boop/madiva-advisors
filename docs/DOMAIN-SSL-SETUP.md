# Domain and SSL setup: madiva.in

Last verified: 13 Dec 2026 (IST). No passwords, keys or codes are stored in this file.

## Summary

| Item | Value |
|---|---|
| Repository | `skjha0590-boop/madiva-advisors` (public, user-level GitHub account) |
| Previous public URL | `https://skjha0590-boop.github.io/madiva-advisors/` |
| Production domain | `https://madiva.in` (canonical, apex) |
| Alternate host | `www.madiva.in`, redirects to the apex |
| Registrar and DNS provider | GoDaddy (nameservers `ns53.domaincontrol.com`, `ns54.domaincontrol.com`) |
| HTTPS | GitHub-managed certificate, Enforce HTTPS enabled in Settings, Pages |
| Site type | Project site with a custom domain, built by GitHub Actions (`pages.yml`) |

## DNS records (read from public DNS on 13 Dec 2026)

| Type | Host | Value | Purpose |
|---|---|---|---|
| A | @ | 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 | GitHub Pages apex |
| CNAME | www | skjha0590-boop.github.io. | www to GitHub Pages |
| MX | @ | 10 mailstore1.secureserver.net., 0 smtp.secureserver.net. | Existing GoDaddy mail, unchanged |
| TXT | @ | `v=spf1 include:secureserver.net -all` | SPF for the existing mail, unchanged |
| AAAA | @ | none | Not configured |
| CAA | @ | none | No restriction on certificate issuers |

DKIM and DMARC records were not looked up and are not documented here. Check them in the GoDaddy DNS manager before changing any DNS.

## Redirect tests (13 Dec 2026, real browser)

| Test | Result |
|---|---|
| `https://skjha0590-boop.github.io/madiva-advisors/services.html?x=1` | PASS: lands on `https://madiva.in/services.html?x=1` (path and query kept) |
| `http://www.madiva.in/services.html` | PASS: lands on `https://madiva.in/` |
| `https://madiva.in` over HTTPS | PASS: loads with a valid certificate |

Not recorded: certificate expiry date and the HTTP apex redirect in a separate test. Read the expiry in the browser certificate viewer.

## How to change the domain setting

GitHub, repository, Settings, Pages, Custom domain. Enter `madiva.in`, Save, wait for the DNS check, then tick Enforce HTTPS. With Actions-based publishing a `CNAME` file in the repository is not needed.

## Certificate renewal

GitHub issues and renews the certificate automatically while the DNS records above stay in place. If the A or CNAME records are changed, HTTPS can fail until GitHub re-checks DNS. Do not add a CAA record unless it permits `letsencrypt.org`.

## Renewal responsibilities

The domain registration is held at GoDaddy by the account owner. Renew it before expiry; an expired domain takes the site and the GoDaddy mailboxes offline.
