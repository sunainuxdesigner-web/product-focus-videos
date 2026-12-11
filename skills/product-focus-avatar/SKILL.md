---
name: product-focus-avatar
description: Turn a person's own photo (or a description) into a cartoon avatar that presents videos for any product. It writes the prompt for an 8-pose sheet, takes the sheet from any free image AI, a connected image API or a code-drawn original, cuts it into transparent poses, swaps each pose's own drawn mouths in place on every syllable (Rhubarb + loudness), adds blinks and builds an animated-explainer reel around it with motion effects, event sound and a pace check. Consent first. Use when someone wants to "make me a cartoon", "use my avatar", "turn my photo into a character", a presenter or talking cartoon, or an animated explainer reel with their own character.
---

# Your own avatar (photo → cartoon → talking presenter)

Read `references/shared/RULES.md`, `WORKFLOW.md`, `CAST.md`, `MOTION-EFFECTS.md`, `SHORT-FORM-CRAFT.md`, `PIPELINE.md` and `SOUND.md` first, and the product's brand brain if there is one.

## Ask first (always, before any output)

Ask in **one message**, each with a suggested answer. Skip what the brain, the cast or `STYLE-LOCK.md` already answer.

1. **Whose face?** Your own photo, someone who said yes (consent), or an original character with no real face? **Never make an avatar of a person who hasn't agreed, a celebrity or a public figure.**
2. **Where does the art come from?** (see the routes below) Suggested: **A, a free image AI you already use.**
3. **Outfit and look.** What should the avatar wear? (Suggest something plain that fits the brand, with a small mark in a brand colour; no logos of other companies.) Hair, glasses, anything that must match.
4. **On-screen handle or name** for the chip, e.g. `@your_handle`.
5. **Voice.** Your own recorded voice, a TTS voice from `voices.json`, or another you name.
6. **The video.** Topic, hook, length (30–45 s), the CTA (comment keyword, link, or both).
7. **How much I do alone** and the **credit budget** (`WORKFLOW.md` §1A, 7–8).

## Routes to the pose sheet

| Route | When | What Claude does |
|---|---|---|
| **A · Any free image AI** (ChatGPT, Gemini, Canva, Copilot…) | Default; costs nothing extra | Writes the exact prompt below. You upload your photo there, paste the prompt and send the sheet back |
| **B · A connected image API** (e.g. Higgsfield Soul, or any image model your tool can call) | You already have a key and asked for it | States the cost first and waits for OK. Reads the key from an environment variable; **never prints it or writes it to a file**. Generates the sheet, then checks it like route A |
| **C · Drawn in code** | No photo, or you want an original mascot | Follows `CAST.md` "Create one for us": a layered SVG rig with blinks and 6–9 mouth shapes. No photo needed |

### The pose-sheet prompt (route A or B)

Fill the brackets, then paste it with the photo:

```
Turn the person in this photo into a bold comic-style cartoon character, keeping their face, hair and any beard or glasses recognisable.
Make ONE image: a grid of 8 poses, 4 across and 2 down, every cell the same size, on a flat pure magenta background (#FF00FF)
with no shadows, gradients or floor. Same character, same outfit and same size in every cell, from the waist up, centred.
Outfit: [a plain black crew-neck t-shirt with a small amber "PF" mark on the chest].
Mouth CLOSED and relaxed in every pose (it will be animated later).
Poses, left to right, top row: 1 holding up one finger, 2 pointing to the side, 3 thinking with a hand on the chin, 4 shocked with both hands on the cheeks.
Bottom row: 5 waving, 6 holding a phone, 7 thumbs up, 8 winking with two finger-guns.
No text, no captions, no watermark, no border lines between cells.
```

### The talking-strip prompt (one message per pose: this is what makes the lip-sync look real)

Put each cut pose on a flat magenta canvas (about 700×700, the pose ~600 px wide). Make **one** talking strip by hand for a front-facing pose first (or take the closed / open / oh cells from the first approved strip); that becomes the **mouth reference**. Then send one image-AI message per pose, attaching **two images: the pose first, the mouth reference second**, and change only the bracket line:

```
Image 1 is my cartoon character in one pose. Image 2 shows how his mouth should look when talking.

Keep Image 1 EXACTLY the same: same face, eyes, eyebrows, hair, beard, hands, fingers, arms, t-shirt, outline thickness, colours, shading, size and position. Do not move, redraw or restyle anything except the lips and mouth. Do not change the hand gesture.

Make ONE wide image: a 3 by 1 grid of three identical copies of Image 1, each cell the same size, side by side, with the character in the same place in every cell:
1. mouth CLOSED: lips together, small relaxed smile (same as Image 1)
2. mouth OPEN mid-word: lips parted, top teeth just showing, a hint of tongue, exactly like the middle face in Image 2
3. mouth ROUND, as if saying "oh": lips pushed forward in a small round shape, exactly like the right face in Image 2

The mouth must stay the same size and in the same spot in all three. The beard and moustache around it stay unchanged. Lip colour and teeth match Image 2.

[Pose: index finger raised.]
The hand must not cover the mouth in any copy.

Background: flat pure magenta (#FF00FF) everywhere, no shadows, no gradient, no floor. No text, no labels, no borders or lines between cells, no watermark. Same comic-illustration style as Image 1.
```

| Pose | Bracket line |
|---|---|
| one | `[Pose: index finger raised.]` |
| point | `[Pose: pointing to the side with his right hand.]` |
| think | `[Pose: thinking, hand under the chin; the hand stays below the lips.]` |
| shock | `[Pose: shocked, both hands on his cheeks; the hands stay beside the mouth.]` |
| wave | `[Pose: waving with an open hand.]` |
| phone | `[Pose: holding a phone up in his left hand.]` |
| thumb | `[Pose: thumbs up.]` |
| wink | `[Pose: winking with two finger-guns; the left eye stays winked in all three copies.]` |

Adjust "his" and the beard line to the person. If hands, hair or face moved in any copy, reply: "Only the mouth may change. The hands and face must be identical in all three."

**Why per pose:** a mouth taken from the *same drawing* blends perfectly; a mouth cut from another drawing and fitted on looks pasted on (we tried; it does). Give every pose its own strip (one image-AI message per pose: attach the pose, then a mouth reference, and change only the pose line), so whichever pose is on screen keeps talking. A pose without a strip may only appear on a pause, mouth closed. Switch poses on a closed-mouth frame so the cut lands between syllables.

**Check the sheet before cutting:** 8 cells, same face and outfit in all, mouths closed, flat magenta with no magenta on the character. In a talking strip, only the mouth may change. If one pose or copy drifts (hands moved, face turned), ask for it again rather than accepting it.

## Build

The order of what the person makes and what Claude does (the full walk-through for people is `AVATAR-AND-LIP-SYNC.md` in the repo):

1. **Cut the poses:** `python references/shared/tools/avatar_cut.py sheet.png avatar/` → `one.png … wink.png`, `poses.json` and two check sheets (light and dark). Look at both: no magenta fringe, nothing clipped. Grids other than 4×2 take `cols rows names`.
2. **Prepare the uploads and the mouth reference:** `python references/shared/tools/pose_canvas.py avatar/<pose>.png talk-src/<pose>.png` for every pose (each pose on a 700×700 magenta square). Give the person the single-pose talking-strip prompt for their most front-facing pose; its result is the **mouth reference** (and that pose's strip). Then give the per-pose prompt and the table above, one message per pose, with the pose and the reference attached. Ask them to save the strips as `talk-<pose>.png`. Check every strip yourself before using it: only the mouth may change.
3. **Make each pose talk:** `python references/shared/tools/talk_pose.py talk-<pose>.png talk/<pose>`. It cuts the strip (3×1), finds the mouth from where the copies differ, keeps the closed copy as the base and writes feathered `open.png` / `oh.png` patches with a generous box (nose to chin, cheek to cheek) and no colour shift (colour-match greys beards; `talk_strip.py … match=1` only for smooth skin), finds the eyes and the lid skin colour for blinks (a shut, winking eye gets none), and writes `talk.json` + `check.png`. **Look at every `check.png`:** the edge must be invisible. If the face moved, ask for that strip again. For a hand-picked box use `talk_strip.py cut/ talk/<pose> <cx> <cy> <w> <h>`. Save the talking poses in the cast entry.
3. **Voice:** generate or record the line. Get word timings (Whisper with word timestamps, or the TTS word timings), and align them to the exact script spelling so captions never show a mishearing.
4. **Lip-sync (simple, like a cartoon):** the goal is believable flapping, not every phoneme. `ffmpeg -i voice.mp3 -ac 1 -ar 16000 voice16.wav`, then Rhubarb with the script as dialog text (`rhubarb -q -f json -d script.txt voice16.wav > mouth.json`; add `-r phonetic` for Hindi and other non-English lines), then `python references/shared/tools/mouth_track.py mouth.json voice16.wav track.txt <seconds>`: one letter per frame at 30 fps (E, F → `u` round; C, D, H → `o` open; B → open only while the voice is loud; A, G, X → `c` closed; no 1-frame states; about 5 changes a second). Crop the mouth from 1 s of rendered frames and look at it before the full render.
5. **Page:** a 1080×1920 HTML page (`PIPELINE.md` contract). `python references/shared/tools/avatar_data.py talk/ track.txt data.js`, then load `data.js` and `references/shared/tools/talking-avatar.js` and call `TalkingAvatar({ el, dir: 'talk', poses: POSEMETA, track: TRACK, width: 444, timeline })` and `render(t)` every frame. It shows the base pose and only the patch for the current state (opacity 0/1), blinks every 3.4 s, and slides every pose switch to the nearest closed-mouth frame. **Every pose talks:** a new pose on each beat of the script (it should fit the words: wave on "I didn't", shocked on "wild", thumbs up on "free"), held 1 s or more. Bottom-centre, the bust cut by the frame edge, a squash-pop on each switch, a 1–2 px dip on open syllables, a little walk between sections. Captions are optional: the lip-sync and the voice carry the words, so the screen shows short headline words; ship an `.srt` either way. Choose effects from `MOTION-EFFECTS.md` that each explain one line. A worked example is the intro reel's source in the repo (`media/intro-reel/source/`).
6. **Sound:** a ducked 120 bpm bed and one SFX per on-screen event (`SOUND.md`, `MOTION-EFFECTS.md` → "Sound events").
7. **Stills first:** render 6–12 stills at key moments and look at them before the full render (overlaps, safe zones, faces cut off).
8. **Render, mix, check:** `render-film.mjs`, `mix.sh` (MUSIC_DB=-20), `check.sh video.mp4 1` (an animated explainer must never sit still for more than 1 s; first 2 s never still).
9. **Approve and lock:** the approved avatar joins the cast (`CAST.md` entry with art, mouths, voice) and the style goes into `STYLE-LOCK.md`, so every next video keeps it.

## Swapping the art later

Everything reads the poses by name. A new sheet (a new outfit, a cleaner face) → re-run steps 1–3 (new strips too), then `avatar_data.py`, re-render. The script, voice, timings and sound stay.

## Never

- An avatar of someone without their consent, or one that resembles a celebrity, a public figure or another brand's mascot.
- Use the avatar to give a fake testimonial or pretend to be a customer. Your avatar speaks as you.
- Paste an API key into chat, a file or a commit.
