#!/usr/bin/env bash
# Transcribe a take: takes/transcribe.sh <audio or video file> <id> <rough|clean>
# Writes takes/<id>/<rough|clean>-<date>.{srt,txt} from the file's audio, with Whisper (large-v3-turbo
# on Apple silicon through mlx-whisper; the model downloads once, about 1.6 GB). Screen Studio keeps
# the microphone render in <project>.screenstudio/cache/audio-render/*.m4a; that file is the input.
# Whisper hears "ankka" as "anchor"; the script corrects that one word, nothing else.
set -euo pipefail
src="${1:?audio or video file}"; id="${2:?episode id}"; kind="${3:?rough or clean}"
here="$(cd "$(dirname "$0")" && pwd)"
out="$here/$id"; name="$kind-$(date +%F-%H%M)"
mkdir -p "$out"
tmp="$(mktemp -d)"
ffmpeg -y -v error -i "$src" -vn -ac 1 -ar 16000 "$tmp/take.wav"
uvx --from mlx-whisper mlx_whisper "$tmp/take.wav" --model mlx-community/whisper-large-v3-turbo \
  --language en --output-dir "$tmp" --output-format srt --output-name take >/dev/null
uvx --from mlx-whisper mlx_whisper "$tmp/take.wav" --model mlx-community/whisper-large-v3-turbo \
  --language en --output-dir "$tmp" --output-format txt --output-name take >/dev/null
for ext in srt txt; do
  perl -pe 's/\b[Aa]nchors?\b/ankka/g' "$tmp/take.$ext" > "$out/$name.$ext"
done
rm -rf "$tmp"
echo "$out/$name.srt"
echo "$out/$name.txt"
