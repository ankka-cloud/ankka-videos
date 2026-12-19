#!/usr/bin/env bash
# Render AN-17, the ankka family, and cut it into one clip for each of I2's beats 2 to 10.
#
#   visuals/src/motion/AN-17.sh [scale]     0.5 for 1080p (default), 1 for 4K
#
# A step is 2.5 s, STEP in src/diagrams/make-i2-visuals.py; the ninth clip is the finished picture.
set -euo pipefail
cd "$(dirname "$0")"
out="../../render/AN-17"
node render.mjs AN-17.svg "$out" 23 30 "${1:-0.5}"
for k in 1 2 3 4 5 6 7 8 9; do
  frames=75; [ "$k" = 9 ] && frames=90
  ffmpeg -loglevel error -y -framerate 30 -start_number $(( (k - 1) * 75 )) -i "$out/f%04d.png" \
    -frames:v "$frames" -c:v libx264 -pix_fmt yuv420p -crf 16 "$out/AN-17-$k.mp4"
done
echo "wrote $out/AN-17-1.mp4 to AN-17-9.mp4"
