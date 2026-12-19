#!/usr/bin/env bash
# Render I2's scenes of what each project does, AN-18 to AN-25, each for the length its source names.
#
#   visuals/src/motion/I2-scenes.sh [scale] [id ...]     0.5 for 1080p (default), 1 for 4K
#
# The sources are written by src/diagrams/make-i2-scenes.py. Four render at a time.
set -euo pipefail
cd "$(dirname "$0")"
scale="${1:-0.5}"; shift || true
ids=("$@"); [ ${#ids[@]} -eq 0 ] && ids=(AN-18 AN-19 AN-20 AN-21 AN-22 AN-23 AN-24 AN-25)
running=0
for id in "${ids[@]}"; do
  secs="$(grep -oE 'animation-duration: [0-9.]+s' "$id.svg" | head -1 | grep -oE '[0-9.]+')"
  node render.mjs "$id.svg" "../../render/$id" "$secs" 30 "$scale" 2>&1 | grep wrote &
  running=$((running + 1))
  if [ "$running" -ge 4 ]; then wait; running=0; fi
done
wait
