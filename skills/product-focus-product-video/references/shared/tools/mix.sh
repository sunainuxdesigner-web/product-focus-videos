#!/usr/bin/env bash
# Mixes and encodes a rendered video: PNG frames + speech + music + sfx → final MP4 at -14 LUFS.
# Voice is levelled to -16 LUFS, music is sidechain-ducked under the voice, SFX sit at -7 dB.
# Usage: OUT=final.mp4 DURATION=42.4 [MUSIC_DB=-20] [VOICE_NORM=1] bash mix.sh <frames-dir> <speech.wav> <music.wav> <sfx.wav>
#   MUSIC_DB: -20 for talky reels, -16 for product films, -13 for a scored investor film.
#   VOICE_NORM=0 if the speech spine is already levelled line by line.
set -euo pipefail
FR=$1; SP=$2; MU=$3; FX=$4; D=${DURATION:?set DURATION in seconds}; OUT=${OUT:-final.mp4}
NORM=""; [ "${VOICE_NORM:-1}" = "1" ] && NORM="loudnorm=I=-16:TP=-2:LRA=7,"
ffmpeg -v error -y -framerate 30 -i "$FR/f%05d.png" -i "$SP" -i "$MU" -i "$FX" -filter_complex "\
[1:a]aresample=48000,${NORM}apad,atrim=0:$D,pan=stereo|c0=c0|c1=c0,asplit[sp][sc];\
[2:a]volume=${MUSIC_DB:--16}dB[mu];[mu][sc]sidechaincompress=threshold=0.012:ratio=6:attack=15:release=400[duck];\
[3:a]volume=-7dB[fx];\
[duck][sp][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=192000,alimiter=limit=0.8:level=0,aresample=48000[a]" \
  -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -t $D -movflags +faststart \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$OUT"
echo "wrote $OUT"; ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tail -2
