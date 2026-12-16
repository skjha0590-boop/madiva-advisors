# Handover

## Accounts and ownership

| Item | Owner / where |
|---|---|
| GitHub repository `skjha0590-boop/madiva-advisors` | Sumit Kumar Jha |
| Domain `madiva.in`, DNS, GoDaddy mail | GoDaddy account of the firm |
| Supabase project `madiva-portal` (ref `mysdjdkgpwudrrrwdgag`, ap-south-1, free plan) | Sumit Kumar Jha |
| Google Search Console property and sitemap | Sumit Kumar Jha |

No passwords, tokens or recovery codes are stored in the repository or in these documents.

## Database (Supabase)

- Phase 2 security verification: PASS (33 of 33 checks; run inside a rolled-back transaction).
- Phase 3 tables: `reg_category`, `reg_taxpayer`, `reg_notice`, `reg_meta`, `reg_rule`, `reg_job_log`, `reg_occurrence`, `reg_source`, `reg_source_run`. Row-level security is on; public roles can only read.
- Seed: 85 rules (48 standard, 7 official, 30 pending verification), 12 taxpayer types, 4 notices, 22 sources, 8 categories.
- Calendar equivalence test (read-only): the generator logic run against live `reg_rule` yields the same records as the website's static data (291 records, identical content hash) after the West Bengal update below.

## West Bengal professional tax update (13 Dec 2026)

Source read: Notification No. 06-F.T. dated 2 Jan 2015, Finance Department (Revenue), West Bengal, amending Rule 12 of the 1979 Rules, effective 1 Apr 2014 (stored copy on comtax.wb.gov.in). Later amendments were not checked.

| Rule id | Before | After |
|---|---|---|
| `wbpt` | Monthly, 21st, "reported" (pending), all months | Rule 12(3)(a): tax for the first eleven months paid within 21 days from month end; March has no monthly payment; tier standard; months May to March only |
| `wbptret` | none | New: Form III annual return, 30 April (Rule 12(1)); balance tax and late fee before filing (Rule 12(3)(b), (c)) |
| `wbptcert` | none | New: certificate of compliance, Rule 12(11), 31 October, applicable only to employers under section 15(1a) |
| `wbptec` | 31 Jul 2027 reported | Unchanged and still pending; the rule text has no date for enrolled persons |
| `wbptreg` | pending | Unchanged, note updated |

Tax slabs and rates were not in the notification and are not published on the site.

## Pending actions that only the owner can perform

1. Approve the Supabase confirmation prompt, or run the SQL in `docs/sql/` in the Supabase SQL editor: `phase3d_reg_generate.sql` first, then `phase3e_schedule.sql`.
2. Create the first admin account by signing up yourself on the admin page once it is deployed. No password is created or stored by the build.
3. WhatsApp Business verification, email provider choice and credentials, LinkedIn, Facebook and Instagram authorisation.
4. Any login, OTP or CAPTCHA on government portals. Six sites block automated readers and are verified by hand.

## Known limits

- The first scheduled GitHub monitor run is 14 Dec 2026 06:00 IST; its result has not yet been checked.
- The daily database job has not run yet, so no real scheduler execution is claimed.

## Security hardening (16 Dec 2026)
See `docs/SECURITY.md`. Files added/changed: `src/assets_src/protect.js`, `dist/assets/config.js` (PROTECT block), `src/security.py` (new), `src/build.py` (referrer meta + `_headers`), `tools/guard_dist.py` (new), `tools/minify.sh`, `.github/workflows/pages.yml` (minify + guard steps), `.claude/agents/web-security-engineer.md`, docs. Backup taken before changes. Cloudflare Pages migration is prepared as a plan only; no DNS, MX or hosting change has been made.
