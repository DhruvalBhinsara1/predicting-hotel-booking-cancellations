#!/usr/bin/env bash
# Render the generated HTML slides into PNG images and a combined PDF.
# Requires Google Chrome (headless). Run `python3 build.py` first.
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD="$SRC/build"
DIST="$SRC/dist"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"

N=9
mkdir -p "$DIST/png"

# Individual slides -> PNG @ 2x (2160x2700)
for i in $(seq 1 "$N"); do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=2 --window-size=1080,1350 \
    --virtual-time-budget=3000 --run-all-compositor-stages-before-draw \
    --screenshot="$DIST/png/slide-$i.png" "file://$BUILD/slide-$i.html" >/dev/null 2>&1
done

# All slides -> combined PDF (LinkedIn document carousel)
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=4500 --run-all-compositor-stages-before-draw \
  --print-to-pdf="$DIST/Hotel-Cancellations-Carousel.pdf" "file://$BUILD/all.html" >/dev/null 2>&1

echo "rendered $N PNGs + PDF -> $DIST"
