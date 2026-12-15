#!/usr/bin/env bash
# AN-06, the 100-second montage: DG-01, DG-02, DG-09 and DG-14 resolving in turn, each held
# two seconds. Each still fades in from the standard background over 300 ms and back out to it,
# so two diagrams are never on screen at once. A montage of finished stills, so it is an ffmpeg
# composition rather than an SVG scene.
#
#   visuals/src/motion/AN-06.sh         # wide, 1920 x 1080, from render/DG-*.png
#   visuals/src/motion/AN-06.sh tall    # 1080 x 1920, from render/tall/DG-*.png
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
render="$(cd "$here/../../render" && pwd)"
hold=2.0; fade=0.3
order=(DG-01 DG-02 DG-09 DG-14)
clip="$(echo "$hold + 2 * $fade" | bc)"     # fade in, hold, fade out
outstart="$(echo "$hold + $fade" | bc)"

if [ "${1:-wide}" = tall ]; then
  dir="$render/tall"; bg="$render/bg-tall.png"; size="1080:1920"; out="$render/tall/AN-06"
else
  dir="$render"; bg="$render/bg-wide.png"; size="1920:1080"; out="$render/AN-06"
fi
mkdir -p "$out"

inputs=(-loop 1 -t "$clip" -i "$bg")
for id in "${order[@]}"; do
  inputs+=(-loop 1 -t "$clip" -i "$dir/$id.png")
done

n=${#order[@]}
filter="[0:v]scale=$size,setsar=1,split=$n"
for ((i = 0; i < n; i++)); do filter+="[b$i]"; done
filter+=";"
concat=""
for ((i = 0; i < n; i++)); do
  k=$((i + 1))
  filter+="[$k:v]scale=$size,setsar=1,format=rgba,"
  filter+="fade=t=in:st=0:d=$fade:alpha=1,fade=t=out:st=$outstart:d=$fade:alpha=1[a$i];"
  filter+="[b$i][a$i]overlay=format=auto[c$i];"
  concat+="[c$i]"
done
filter+="${concat}concat=n=$n:v=1:a=0,format=yuv420p[out]"

ffmpeg -loglevel error -y "${inputs[@]}" -filter_complex "$filter" -map "[out]" \
  -r 30 -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart "$out/AN-06.mp4"
echo "wrote $out/AN-06.mp4"
