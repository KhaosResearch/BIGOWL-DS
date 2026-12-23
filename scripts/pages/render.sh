#!/usr/bin/env bash
# Draws the diagrams again after a change in a .dot file. Needs Node.js. The .svg files are committed, so CI does not.
set -euo pipefail
cd "$(dirname "$0")"
for f in *.dot; do
  # Without the XML header, which is not valid inside a page.
  npx --yes @hpcc-js/wasm-graphviz-cli@1.12.2 -K dot -T svg "$f" | sed -n '/<svg/,$p' > "${f%.dot}.svg"
done
# The home page and the README show this one as an image. White background, to read it in the dark theme of GitHub.
mkdir -p ../../docs/images && cp BIGOWL.svg ../../docs/images/modules.svg
