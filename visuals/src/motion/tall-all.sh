#!/usr/bin/env bash
# Derive and render the 9:16 variant of every diagram and animation.
#
#   visuals/src/motion/tall-all.sh            # everything
#   visuals/src/motion/tall-all.sh DG-05 AN-02  # named ids only
#
# Diagrams: src/diagrams/<id>.svg -> src/diagrams/tall/<id>.svg -> render/tall/<id>.png (1080 x 1920).
# Animations: src/motion/<id>.svg -> src/motion/tall/<id>.svg -> render/tall/<id>/<id>.mp4; the
# duration is read from the `.a { animation-duration: Ns }` rule in the source.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
src="$(cd "$here/.." && pwd)"
render="$(cd "$src/../render" && pwd)/tall"
chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
mkdir -p "$src/diagrams/tall" "$here/tall" "$render"

ids=("$@")
if [ ${#ids[@]} -eq 0 ]; then
  for f in "$src"/diagrams/DG-*.svg "$here"/AN-*.svg; do
    id="$(basename "$f" .svg)"
    [ "$id" = "AN-05" ] && continue   # the card system is 16:9 by nature; CD-05 is its tall form
    ids+=("$id")
  done
fi

for id in "${ids[@]}"; do
  case "$id" in
    DG-*)
      node "$here/tall.mjs" "$src/diagrams/$id.svg" "$src/diagrams/tall/$id.svg"
      "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1080,1920 \
        --virtual-time-budget=5000 --screenshot="$render/$id.png" \
        "file://$src/diagrams/tall/$id.svg" 2>/dev/null
      echo "rendered $render/$id.png"
      ;;
    AN-*)
      node "$here/tall.mjs" "$here/$id.svg" "$here/tall/$id.svg"
      secs="$(grep -oE 'animation-duration:\s*[0-9.]+s' "$here/$id.svg" | head -1 | grep -oE '[0-9.]+')"
      if [ -z "$secs" ]; then echo "no animation-duration in $id.svg" >&2; exit 1; fi
      (cd "$here" && node render.mjs "tall/$id.svg" "$render/$id" "$secs" 30 1)
      ;;
    *) echo "unknown id $id" >&2; exit 1 ;;
  esac
done
