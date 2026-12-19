#!/bin/sh
# Stamp a content hash onto the stylesheet link in every page, so browsers
# fetch new CSS whenever it changes. Run before committing CSS changes.
set -e
cd "$(git rev-parse --show-toplevel)"
v=$(shasum site/assets/style.css | cut -c1-8)
find site -name '*.html' -exec sed -i '' -E "s#href=\"/assets/style\.css(\?v=[^\"]*)?\"#href=\"/assets/style.css?v=$v\"#" {} +
echo "style.css?v=$v"
