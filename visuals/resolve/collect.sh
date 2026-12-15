#!/usr/bin/env bash
# Gather every render into the bin layout the Resolve template imports: render/resolve-bin/.
# Rerun after any render; names are stable so Resolve relinks.
set -euo pipefail

render="$(cd "$(dirname "$0")/../render" && pwd)"
bin="$render/resolve-bin"
rm -rf "$bin"
mkdir -p "$bin"/{cards,backgrounds,diagrams,motion,tall/diagrams,tall/motion}

cp "$render"/CD-*.png "$bin/cards/"
cp "$render"/bg-wide.png "$render"/bg-tall.png "$bin/backgrounds/"
cp "$render"/DG-*.png "$bin/diagrams/"
for d in "$render"/AN-*/; do id="$(basename "$d")"; cp "$d/$id.mp4" "$bin/motion/"; done
cp "$render"/tall/DG-*.png "$bin/tall/diagrams/"
for d in "$render"/tall/AN-*/; do id="$(basename "$d")"; cp "$d/$id.mp4" "$bin/tall/motion/"; done

find "$bin" -type f | wc -l | xargs echo "files in $bin:"
