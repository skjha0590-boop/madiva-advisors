#!/bin/sh
# Production build of assets: minify JS/CSS in the PUBLISHED folder, never produce source maps. Readable sources stay in the repository.
# Usage: tools/minify.sh [dist-dir]   (needs terser and clean-css-cli: npm install --no-save terser clean-css-cli --prefix /tmp/mn)
set -e
cd "$(dirname "$0")/.."
D="${1:-dist}"
M="${MINIFY_BIN:-/tmp/mn/node_modules/.bin}"
for f in site protect; do "$M/terser" src/assets_src/$f.js -c -m --no-source-map -o "$D/assets/$f.js"; done
"$M/cleancss" -O2 src/assets_src/style.css -o "$D/assets/style.css"
# config.js stays readable on purpose: it is the central settings file (SITE_CONFIG).
for f in "$D"/assets/*.js; do
  b=$(basename "$f")
  case "$b" in config.js|site.js|protect.js) continue;; esac
  "$M/terser" "$f" -c -m --no-source-map -o "$f.tmp" && mv "$f.tmp" "$f"
done
for f in "$D"/assets/*.css; do
  b=$(basename "$f"); [ "$b" = style.css ] && continue
  "$M/cleancss" -O1 "$f" -o "$f.tmp" && mv "$f.tmp" "$f"
done
find "$D" -name '*.map' -delete
echo "minified $D"
