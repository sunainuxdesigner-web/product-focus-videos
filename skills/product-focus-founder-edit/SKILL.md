---
name: product-focus-founder-edit
description: Edit founders' raw recordings (phone takes to camera, customer visits, skits) for any product into a founders reel, a LinkedIn episode or an insert for an investor or product video. It covers intake and probing, transcripts with word timings, choosing honest lines, cutting on word boundaries, HDR and spatial-audio traps, voice clean-up and levelling, role cards, captions and real-product inserts. Use when founders hand over raw video to edit, for any product.
---

# Editing founders' raw footage (any product)

Read first: `references/shared/RULES.md` and `PIPELINE.md`, plus the **brand brain** ("People": names, exact role wording, who's never shown, how to recognise each founder in footage).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## 1 · Intake

1. **Find the originals.** Ask where they are. Never move or overwrite them; link or copy them into a work folder.
2. **Probe every clip:**
   ```bash
   ffprobe -v error -show_entries stream=index,codec_type,width,height,channels:stream_side_data=rotation -show_entries format=duration -of compact <clip>
   ```
   Note three things:
   - **Rotation:** vertical clips are often stored rotated.
   - **HDR:** bt2020 on iPhones.
   - **The audio tracks:** some iPhones add a near-silent spatial track 0, so use the stereo one (`-map 0:a:1`).
3. **Transcribe with word timings** (mlx_whisper or faster-whisper, run with `python -I`). Save one `<clip>.words.json` per clip.
4. **Build the line table:** clip, seconds, speaker, the exact words, usable or not and why. Save it into the brain's footage list.

## 2 · Choose honest lines

- **Keep:**
  - the founders' own intro and who handles what;
  - real customer or owner reactions, with their consent;
  - the problem in their words;
  - a clean product moment.
- **Cut:**
  - anything that misdescribes the product (or breaks a platform's policy);
  - claims that aren't live;
  - a founder who could read as a customer;
  - private details on screen.
- **Never re-voice a real person,** or change what they said with AI.
- **Founders reel order:** a real hook moment → who we are (every founder) → the problem in a customer's words → the real product answering it → the closing line → the CTA.

## 3 · Cut, colour, sound

- **Cuts:** on word boundaries, with 60–120 ms of air; check by ear. One segment WAV per line, with gaps of 0.15–0.35 s.
- **9:16 crops of landscape:** eyes at about one third from the top, inside y 285–1635. A slow 2–4% push instead of hard jumps; cover a jarring jump cut with a real product insert.
- **HDR → SDR:**
  ```
  scale=in_color_matrix=bt2020:out_color_matrix=bt709,eq=saturation=1.08:contrast=1.04:gamma=0.97,format=yuv420p
  ```
  Match the founders' shots to each other first. No beauty filters, no AI face changes.
- **Audio:**
  1. a high-pass at 80 Hz;
  2. on noisy rooms, Demucs voice separation with 10–20% of the room blended back;
  3. **each line at −16 LUFS;**
  4. music off or at −20 dB under talk;
  5. the final mix at −14 LUFS (`references/shared/tools/mix.sh`).

## 4 · Graphics

- **Role cards** with the brain's exact wording, entering in about 220 ms.
- **Captions:** 1–3 words at a time for reels, full lines for the investor film. Burn them in and export an `.srt`. Spell the product name correctly.
- **Product inserts:** real captures only, in a device frame, with the tap on the real button.
- **The CTA button** in the brand colour, clicked.

## 5 · Check and deliver

- **Run `references/shared/tools/check.sh`,** look at the frame sheet (faces, cards, crops, logo), and transcribe the final mix (every line complete; names and the product name right).
- **Deliver privately:** `.mp4`, `-mobile.mp4`, `.srt`, a cover, and notes listing every source clip and second used. Log it in the brain.
- **An application "founders talking" video** (e.g. YC) is never edited; only check it (length, level, faces) and report.
