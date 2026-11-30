#!/bin/zsh
# Build one Slidev deck into talks/<slug>/ (relative base, works under any URL).
# Usage: ./build-deck.sh <deck.md in ~/Downloads/web-trial/slidev> <slug> <pdf>
# Example: ./build-deck.sh ccs-margnet.md ccs26-margnet ~/Downloads/ccs-margnet.pdf
set -euo pipefail
SRC_DIR=~/Downloads/web-trial/slidev
DECK=$1; SLUG=$2; PDF=$3
OUT=${0:A:h}/talks/$SLUG
TMP=$SRC_DIR/.build-$SLUG.md

# Hash routing so slide URLs work on GitHub Pages without a per-deck 404 fallback.
python3 -c "import sys; s=open(sys.argv[1]).read(); open(sys.argv[2],'w').write(s.replace('mdc: true\n','mdc: true\nrouterMode: hash\n',1))" "$SRC_DIR/$DECK" "$TMP"
trap 'rm -f "$TMP"' EXIT
rm -rf "$OUT"
(cd "$SRC_DIR" && ./node_modules/.bin/slidev build "$TMP" --base "./" --out "$OUT" --without-notes)

# public/ is shared by all decks in SRC_DIR; keep only this deck's images.
rm -rf "$OUT"/crypto "$OUT"/img/omoe "$OUT"/img/tee "$OUT"/img/*.png "$OUT"/_redirects "$OUT"/404.html
cp "$PDF" "$OUT/slides.pdf"
du -sh "$OUT"
