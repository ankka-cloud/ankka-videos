#!/usr/bin/env bash
# Make an episode's screen master from a Screen Studio project without Screen Studio's export:
#   takes/master.sh "<project>.screenstudio" <id> [clean|rough]
# The project's recording is HLS (an init MP4 and .m4s fragments under recording/); this joins
# them without re-encoding, then writes a constant 30 fps H.264 copy for Resolve. No zooms, no
# cursor smoothing, no padding: the bare window, which is what the plan's masters are.
set -euo pipefail
proj="${1:?Screen Studio project}"; id="${2:?episode id}"; kind="${3:-clean}"
out="$HOME/Movies/ankka-videos/$id"; mkdir -p "$out"
pl="$(ls "$proj"/recording/channel-1-*.m3u8 | head -1)"
ffmpeg -y -v error -allowed_extensions ALL -i "$pl" -c copy "$out/$id-$kind-raw.mp4"
ffmpeg -y -v error -i "$out/$id-$kind-raw.mp4" -vf fps=30 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p \
  -movflags +faststart "$out/$id-$kind.mp4"
ffprobe -v error -show_entries stream=width,height,avg_frame_rate:format=duration -of csv=p=0 "$out/$id-$kind.mp4"
echo "$out/$id-$kind.mp4"
