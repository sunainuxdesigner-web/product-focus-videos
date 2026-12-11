#!/usr/bin/env bash
# The pre-delivery checks for any video. Usage: bash check.sh <video.mp4> [max-still-seconds=3] [banned-regex]
# Prints: loudness, the attention check, a frame sheet path. Then run a transcript (see PIPELINE.md) and look at the sheet.
set -euo pipefail
V=$1; MAX=${2:-3}; BAN=${3:-"demo|sample|practice preview|example|illustrat|pitch"}; HERE="$(cd "$(dirname "$0")" && pwd)"
echo "== loudness (want I ≈ -14 LUFS, peak ≤ -1.5)"; ffmpeg -hide_banner -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tail -2
echo "== attention (no still stretch over ${MAX}s)"; ${PY:-python3} -I "$HERE/distractatron.py" "$V" "$MAX"
S="${V%.*}-sheet.png"; ffmpeg -v error -y -i "$V" -vf "fps=1/1.6,scale=270:-1,tile=9x3" -frames:v 1 "$S"; echo "== frame sheet: $S (look at it)"
SRT="${V%.*}.srt"
if [ -f "$SRT" ]; then echo "== banned words in $SRT:"; grep -n -i -E "$BAN" "$SRT" || echo "none"; fi
