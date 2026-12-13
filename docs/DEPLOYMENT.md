# Deployment

## Source layout

- `src/build.py`, `src/content*.py`: Python generator for all pages and for `dist/assets/compliance-data.js`.
- `dist/`: generated site that is published. `dist/assets/compliance.js` is hand-written and exists only in `dist/`; the generator does not overwrite it.
- `.github/workflows/pages.yml`: deploys the site and runs the news collector.
- `.github/workflows/compliance-monitor.yml`: runs `tools/compliance/monitor.py` daily at 06:00 IST (`30 0 * * *` UTC).
- `docs/`: this documentation.

## Routine deployment

1. Edit source, run `python3 src/build.py` (prints `built N pages`).
2. Upload changed files to the repository (GitHub, Add file, Upload files, per folder) and commit to `main`.
3. Wait about 30 seconds for the Pages workflow, then test with a cache-busting query, for example `https://madiva.in/assets/compliance.js?t=1`.
4. When `compliance.js` or `compliance-data.js` changes, bump the `?v=` value on the script tags in `src/build.py` so browsers fetch the new file.

## Post-deployment checks

- The calendar page shows "Data source" in the header: "Live database" when the database answers, "Built-in data (static)" otherwise.
- No references to removed items (checked by fetching `index.html`).
- Response of `https://madiva.in/sitemap.xml` is 200.

## Calendar data flow

1. The static data in `compliance-data.js` is always loaded first and always works.
2. The browser then asks the database (read-only, public key, tables `reg_rule` and `reg_occurrence`). If the answer is complete and recent, the page switches to it. On any failure, timeout (6 s), empty answer or old data, the static data stays.
3. The database occurrences are produced by `public.reg_generate()` (SQL in `docs/sql/phase3d_reg_generate.sql`), scheduled daily by `docs/sql/phase3e_schedule.sql`. These two scripts need the owner's confirmation in Supabase before they are applied.

## Rollback

- Site: re-upload the previous version of the file from the repository history (GitHub, file, History, open the older commit, download raw, upload again), or revert the commit in the GitHub web interface.
- Calendar integration only: set `DBC.url` to an empty string in `compliance.js`; the page then uses static data only.
- Database: the generator only rewrites rows in `reg_occurrence` inside the regenerated window. `reg_rule` edits are listed in `docs/HANDOVER.md`.

## Secrets

None are stored in the repository. The only key in the front end is the Supabase publishable key, which is public by design and limited by row-level security to read-only access on the `reg_*` tables.
