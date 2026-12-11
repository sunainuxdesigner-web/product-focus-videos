# The video pipeline (any product)

Every video is code: an HTML page draws any moment with `window.render(t)`, Playwright screenshots it frame by frame, Python composes the voice spine, music and SFX, and ffmpeg mixes and encodes. It's deterministic, reviewable and needs no editor. The portable tools are in `tools/` next to this file. In the commands below, `tools/` means that folder: use its full path, or copy it into the product's `video/` folder first. They're proven on real reels and investor films. The talking-avatar tools (`product-focus-avatar`): `tools/avatar_cut.py` cuts a pose sheet into transparent poses, `tools/pose_canvas.py` puts a pose on magenta for the image AI, `tools/talk_pose.py` turns a per-pose talking strip into the base pose plus in-place mouth patches and blink eyes (the lip-sync method, wrapping `talk_strip.py`), `tools/mouth_track.py` turns Rhubarb + loudness into a 30 fps mouth track, `tools/avatar_data.py` writes the page's `data.js`, and `tools/talking-avatar.js` is the drop-in avatar (`mouth_fit.py` is an older fallback); `MOTION-EFFECTS.md` lists the effects and the 1-second pace check for animated explainers.

**Alternative:** Remotion (React video). Use the installed `remotion-*` skills if the founder asks for Remotion or the product team already uses it. Don't mix both pipelines in one video, and check `remotion-license` before a commercial render.

## Setup (once per machine or product)

| Need | Install / check |
|---|---|
| ffmpeg | `ffmpeg -version` (with libx264 and the loudnorm, ebur128 and sidechaincompress filters) |
| Node + Playwright + Chrome | In the product repo or a `video/` folder: `npm i -D playwright react react-dom qrcode.react` (react and qrcode only for `data-qr`). Chrome is used via `channel: 'chrome'`, or set `CHROME_PATH` |
| Python 3.10+ venv | `numpy scipy soundfile`. Use `mlx_whisper` (Apple silicon) or `faster-whisper` for transcripts and word timings. Run scripts with `python -I` |
| Optional | Rhubarb Lip Sync (character mouths), Demucs (voice clean-up), Kokoro ONNX (free narrator) |
| TTS | ElevenLabs (connector `creative_*` tools; **costs credits**) or Kokoro (free, local) |

**Every install is a download:** ask the founder first, and state the package, its source and its size.

## The page contract (`render-film.mjs`)

- `window.DURATION = <seconds>`
- `window.ready`: a Promise that resolves when fonts and images have loaded (`document.fonts.ready` + image decode)
- `window.render(t)`: a **pure function of t.** Set every element's style for time t; no CSS transitions, no timers, no randomness without a seed.
- Any `<div data-qr>` is filled with a real QR to `QR_URL`. Put it inside a white box with a quiet zone so it scans.
- Load the timeline (lines, word timings, phrases) from a generated `<name>-data.js`.

```bash
PAGE=$PWD/video/ep1.html W=1080 H=1920 QR_URL=https://product.site/ node tools/render-film.mjs work/ep1/frames 30
```

Render long videos in 3 parallel parts by passing `[from] [to]`.

## The voice spine

1. **One TTS take per line.** Save `<id>.mp3` and the word timings (ElevenLabs returns them; otherwise run Whisper with word timestamps).
2. **Build `speech.wav`.** Place lines with natural gaps (0.15–0.35 s), apply per-character pitch and speed when one voice plays two characters (e.g. pitch 0.94 for the elder, 1.035 with 1.09 speed for the younger), and level each line.
3. **Write `timeline.json`**: duration, and per line the start, end, words with times, and subtitle phrases. Export `<name>-data.js` for the page, and the `.srt`.
4. **For characters:** run Rhubarb (`-r phonetic` for non-English) per line, and draw the mouth shape over the approved character art at its mouth point every frame. Never redraw the characters.

## Music and SFX

Write a `<name>_music.py` that reads `timeline.json` and writes `music.wav` (stereo bed) and `sfx.wav`, placing each SFX at **word times** (`W(line, word)`), not at guessed seconds. Use `tools/synth_kit.py` for the bed and `tools/sfx_kit.py` for effects. See `SOUND.md`.

## Mix

```bash
OUT=out/ep1.mp4 DURATION=42.4 MUSIC_DB=-20 bash tools/mix.sh work/ep1/frames work/ep1/speech.wav work/ep1/music.wav work/ep1/sfx.wav
```

What the mix does:

- the voice is levelled to −16 LUFS;
- the music is sidechain-ducked under it;
- the SFX go in at −7 dB;
- the final file is −14 LUFS, true peak −1.5;
- H.264 CRF 18, AAC 256k, bt709, faststart.

Make a mobile copy with: `ffmpeg -i X.mp4 -vf scale=720:-2 -c:v libx264 -crf 26 -c:a aac -b:a 128k -movflags +faststart X-mobile.mp4`.

## Raw footage traps

- **iPhone HDR (bt2020):** `scale=in_color_matrix=bt2020:out_color_matrix=bt709,eq=saturation=1.08:contrast=1.04:gamma=0.97`.
- **Newer iPhones may record a near-silent spatial track 0:** probe every audio stream and use the stereo one (`-map 0:a:1`).
- **Vertical clips stored rotated:** read the rotation side data before cropping.

## Checks (before anything is delivered)

```bash
PY=<venv python> bash tools/check.sh out/ep1.mp4 3
```

It reports loudness, the attention check (`distractatron.py`) and a frame sheet, and greps the `.srt` for banned words. Then:

- **look at the frame sheet** (crops, overlaps, logo, label words, tap landing);
- **transcribe the final mix** and compare it with the script, including the product name's pronunciation;
- **grep the page source** for banned words;
- **list every product frame's source.**

## Gotchas

- Set `page.setDefaultTimeout(5000)` in capture scripts, or one missing button hangs the run.
- z-index every overlay above the character cutouts.
- Never leave the stage empty while a line plays.
- Write Whisper output to a file and read the file.
