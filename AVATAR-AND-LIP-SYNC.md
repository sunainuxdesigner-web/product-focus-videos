# Your talking cartoon avatar: the complete guide

How the intro reel's presenter was made, step by step, so you can make your own: one photo → 8 cartoon poses → every pose talking with its own drawn mouths, lip-synced to the voice, with blinks.

[![The intro reel made this way](media/intro-reel/preview.gif)](media/intro-reel/intro-reel.mp4)

> **The avatar in this guide is the author's own face and is not licensed for reuse.** The images are here only to show the method: do not copy, edit, animate or publish them, or use this avatar in your videos. Make your own from your own photo with the prompts below. See [LICENSE](LICENSE).

**The short version:** you make the pictures in a free image AI (ChatGPT, Gemini, Canva…) by pasting the prompts below. Claude does everything else with the `product-focus-avatar` skill. You can stop reading after "The one prompt" and just answer Claude's questions; the rest explains what happens and how to fix it.

---

## Contents

1. [The one prompt](#1--the-one-prompt)
2. [Before you start](#2--before-you-start)
3. [Step 1 · The pose sheet (image AI)](#3--step-1--the-pose-sheet-image-ai)
4. [Step 2 · Cut the poses (Claude)](#4--step-2--cut-the-poses-claude)
5. [Step 3 · The mouth reference (image AI)](#5--step-3--the-mouth-reference-image-ai)
6. [Step 4 · A talking strip for every pose (image AI)](#6--step-4--a-talking-strip-for-every-pose-image-ai)
7. [Step 5 · Turn each strip into a talking pose (Claude)](#7--step-5--turn-each-strip-into-a-talking-pose-claude)
8. [Step 6 · Voice and word timings](#8--step-6--voice-and-word-timings)
9. [Step 7 · The lip-sync track](#9--step-7--the-lip-sync-track)
10. [Step 8 · Put the avatar in the video](#10--step-8--put-the-avatar-in-the-video)
11. [Step 9 · Render, mix, check](#11--step-9--render-mix-check)
12. [Why it works (and what didn't)](#12--why-it-works-and-what-didnt)
13. [Fixing problems](#13--fixing-problems)
14. [The tools](#14--the-tools)

---

## 1 · The one prompt

Install the skills first ([README → Install](README.md#3--install-it-one-command)), open Claude Code in your product's folder and paste:

```
/product-focus-avatar
Turn me into a talking cartoon presenter for [product]. Ask me your questions first.
Give me the prompts one at a time: the 8-pose sheet (outfit: [a plain black t-shirt]), then the mouth reference, then one talking strip per pose.
When I've saved them, make every pose talk, lip-sync my script in the [voice] voice, add blinks, and build a 40–50 s reel:
the payoff on frame 1, open loops, "Comment [WORD]" at the end. Show me stills before the full render.
```

Claude will ask whose face it is, where the art comes from, the outfit, your handle, the voice and the video, then walk you through the steps below.

---

## 2 · Before you start

- **Consent:** your own face, or someone who said yes. Never a celebrity, a public figure or another brand's mascot.
- **An image AI that keeps a face consistent when you attach images.** ChatGPT worked for the intro reel. Gemini or Canva also work; results vary.
- **On your computer** (the installer checks them and tells you what's missing): ffmpeg, Python 3 with numpy and scipy, Node with Playwright, and Rhubarb Lip Sync (free, [github.com/DanielSWolf/rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync/releases)).
- **A voice:** a TTS voice from [`voices/`](voices/) (ElevenLabs), a free local voice, or your own recording.
- **About an hour,** most of it waiting for the image AI.

---

## 3 · Step 1 · The pose sheet (image AI)

Upload one clear, front-facing photo of yourself to the image AI and paste this (change the outfit line):

```
Turn the person in this photo into a bold comic-style cartoon character, keeping their face, hair and any beard or glasses recognisable.
Make ONE image: a grid of 8 poses, 4 across and 2 down, every cell the same size, on a flat pure magenta background (#FF00FF)
with no shadows, gradients or floor. Same character, same outfit and same size in every cell, from the waist up, centred.
Outfit: [a plain black crew-neck t-shirt].
Mouth CLOSED and relaxed in every pose (it will be animated later).
Poses, left to right, top row: 1 holding up one finger, 2 pointing to the side, 3 thinking with a hand on the chin, 4 shocked with both hands on the cheeks.
Bottom row: 5 waving, 6 holding a phone, 7 thumbs up, 8 winking with two finger-guns.
No text, no captions, no watermark, no border lines between cells.
```

What a good sheet looks like:

![8 poses on magenta](media/avatar-guide/1-pose-sheet.webp)

**Check it:** 8 cells, the same face and outfit in all of them, mouths closed, flat magenta everywhere, and no magenta on the character. If one pose looks off, ask again for just that pose. Save it as `sheet.png` (or .webp / .jpg) in your project and tell Claude.

---

## 4 · Step 2 · Cut the poses (Claude)

Claude runs:

```bash
python tools/avatar_cut.py sheet.png avatar/            # → one.png … wink.png, poses.json, two check sheets
python tools/pose_canvas.py avatar/thumb.png talk-src/thumb.png   # each pose on a 700×700 magenta square, ready to upload
```

`pose_canvas.py` runs once per pose. You get `talk-src/one.png … wink.png`, the files you'll upload in step 4.

![one pose on magenta](media/avatar-guide/3-pose-on-magenta.png)

---

## 5 · Step 3 · The mouth reference (image AI)

All your talking strips should share one mouth style, so make one reference first. Attach your most front-facing pose (for example `talk-src/thumb.png`) and paste:

```
Keep this image exactly the same: same face, pose, hands, outfit, lines, colours, size and framing. Do not redraw or move anything except the mouth.
Make ONE image: a 3 by 1 grid of three identical copies, every cell the same size, where ONLY the mouth changes:
1 mouth closed, small relaxed smile
2 mouth open, mid-word, showing a little of the top teeth
3 mouth small and round, as if saying "oh"
Flat pure magenta background (#FF00FF), no shadows, no text, no borders between cells.
```

Save the result as `mouth-reference.png`. It doubles as that pose's talking strip.

![closed, open, oh](media/avatar-guide/2-mouth-reference.webp)

---

## 6 · Step 4 · A talking strip for every pose (image AI)

**One message per pose.** Attach **two images, in this order:** the pose (`talk-src/<pose>.png`), then `mouth-reference.png`. Paste this and change only the bracket line (and "his"/"beard" to fit you):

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

| File to attach | Bracket line |
|---|---|
| `one.png` | `[Pose: index finger raised.]` |
| `point.png` | `[Pose: pointing to the side with his right hand.]` |
| `think.png` | `[Pose: thinking, hand under the chin; the hand stays below the lips.]` |
| `shock.png` | `[Pose: shocked, both hands on his cheeks; the hands stay beside the mouth.]` |
| `wave.png` | `[Pose: waving with an open hand.]` |
| `phone.png` | `[Pose: holding a phone up in his left hand.]` |
| `thumb.png` | `[Pose: thumbs up.]` |
| `wink.png` | `[Pose: winking with two finger-guns; the left eye stays winked in all three copies.]` |

A good strip (only the mouth changes):

![thumbs up, talking strip](media/avatar-guide/4-talking-strip.webp)

All 8 strips from the intro reel are in [`media/avatar-guide/strips/`](media/avatar-guide/strips/).

**Check each strip before you save it:** put the three copies side by side. If the hands, fingers, hair or face moved in any copy, reply *"Only the mouth may change. The hands and face must be identical in all three."* A small drift is fine (only the mouth area is used), but a moved hand isn't. Save them as `talk-one.png`, `talk-point.png` and so on, and tell Claude. In a hurry? Do 3 or 4 favourite poses first; poses without a strip can still appear on pauses with the mouth closed.

---

## 7 · Step 5 · Turn each strip into a talking pose (Claude)

One command per pose:

```bash
python tools/talk_pose.py talk-thumb.png talk/thumb
```

It does five things:
1. Cuts the strip into closed / open / oh.
2. Finds the mouth from where the copies differ.
3. Keeps the closed copy as the base pose and saves only a feathered mouth patch for open and oh (`talk_strip.py`). The patch box is generous, from nose to chin and cheek to cheek, and there's no colour shift, which would grey a beard.
4. Finds the eyes and samples the eyelid skin colour, for blinks. A winking eye gets no blink.
5. Writes `check.png`: closed | open | oh, close up.

**Look at `check.png`:** the patch edge must be invisible, and nothing but the mouth may change.

![check: closed, open, oh](media/avatar-guide/5-mouth-check.png)

---

## 8 · Step 6 · Voice and word timings

Write the script first, with `product-focus-strategy` or the reel skill: the payoff in the first frame, open loops, one CTA. Then:

- **TTS (ElevenLabs):** generate the whole script in one take, and keep the word timings it returns. Listen to the samples in [`voices/`](voices/); the intro reel uses Bismil.
- **Your own voice:** record it, then get word timings with Whisper (word timestamps on) and align them to the exact script spelling.

Save the voice as `narration.mp3`, and the timings as `words.json` (for the `.srt` and for timing animations to words).

---

## 9 · Step 7 · The lip-sync track

```bash
ffmpeg -i narration.mp3 -ac 1 -ar 16000 voice16.wav
rhubarb -q -f json -d script.txt voice16.wav > mouth.json     # add -r phonetic for Hindi and other non-English lines
python tools/mouth_track.py mouth.json voice16.wav track.txt 47.0
```

`track.txt` holds one letter per frame at 30 fps: `c` closed, `o` open, `u` round. It's simple cartoon lip-sync, not every phoneme:

| Rhubarb shape | Shown as |
|---|---|
| E, F | round (`oh`) |
| C, D, H | open |
| B | open while the voice is loud, otherwise closed |
| A, G, X | closed |

No state lasts a single frame, and the mouth changes about 5 times a second. Looking right matters more than being exact.

---

## 10 · Step 8 · Put the avatar in the video

```bash
python tools/avatar_data.py talk/ track.txt data.js        # window.POSEMETA + window.TRACK for the page
```

In the 1080×1920 render page:

```html
<div id="av"></div>
<script src="data.js"></script>
<script src="talking-avatar.js"></script>
<script>
  const AV = TalkingAvatar({ el: document.getElementById('av'), dir: 'talk', poses: POSEMETA, track: TRACK, width: 444,
    timeline: [[0, 'point'], [2.05, 'wave'], [4.25, 'shock'], [5.45, 'wink'] /* … a pose per beat … */] });
  window.render = (t) => { const a = AV.render(t); /* a.pose, a.since, a.mouth for a squash-pop or a 2 px dip */ };
</script>
```

**Rules that made the intro reel look right:**

- A new pose on each beat of the script, held for 1 s or more. The pose should match the words: wave on "I didn't", shocked on "Wild", thumbs up on "free", one finger on "three things".
- Pose switches slide to the nearest closed-mouth frame on their own, so a cut never lands mid-syllable.
- Only the mouth patch switches, with opacity 0 or 1 and no fades.
- A blink every 3.4 s for 0.1 s: a soft lid in the skin colour plus a dark lash curve.
- Bottom-centre, the bust cut by the frame edge; a quick squash-pop on each pose switch; a 2 px dip while the mouth is open; walk a little between sections.
- No burned-in script captions: the voice and the sync carry the words. Ship an `.srt` for accessibility.

The whole intro reel, page and sound, is in [`media/intro-reel/source/`](media/intro-reel/source/), so you can copy it.

---

## 11 · Step 9 · Render, mix, check

```bash
PAGE=reel.html W=1080 H=1920 node tools/render-film.mjs frames 30
OUT=reel.mp4 DURATION=47 MUSIC_DB=-20 bash tools/mix.sh frames speech.wav music.wav sfx.wav
bash tools/check.sh reel.mp4 1        # −14 LUFS, peak ≤ −1.5, nothing still for more than 1 s, a frame sheet to look at
```

Before the full render, Claude shows you stills and a close-up of one second of the mouth.

---

## 12 · Why it works (and what didn't)

- **The mouths come from the same drawing.** Each pose's open and round mouths are drawn by the image AI on that exact pose. Mouths cut from another drawing and pasted on (we tried an SVG mouth, then fitted mouths) always look stuck on.
- **Only the mouth area swaps.** Swapping whole redrawn frames makes the hair and outlines jitter, because no two AI redraws match exactly. A feathered patch around the mouth hides the drift.
- **Every pose talks.** At first only one "presenter" pose talked and the others popped in silently, which looked stiff. With all 8 talking, the character can gesture on every beat.
- **Simple flapping beats exact phonemes.** Cartoon viewers read rhythm, not lip shapes. Three shapes at about 5 changes a second look natural.

---

## 13 · Fixing problems

| You see | Fix |
|---|---|
| A box or seam around the mouth | Make the box bigger (`talk_pose.py strip out 300 230`) so its soft edge lands in matching skin or beard |
| The beard looks grey or washed out around the mouth | Colour-match is off by default; leave it off on beards (`talk_strip.py … match=1` is only for smooth skin) |
| The mouth jumps sideways or the face shifts when it opens | The image AI moved the face in that copy: ask again with the "only the mouth may change" line |
| A hand covers the mouth | Ask again; the prompt's pose line says where the hand must stay |
| The mouth flickers | Check `track.txt` for 1-frame states (`mouth_track.py` removes them; don't edit the track by hand) |
| A pose change cuts a word | Move that timeline entry to a pause; `talking-avatar.js` already snaps to closed frames within ±5 frames |
| Blink lids are the wrong colour, or show on a winking eye | Edit the `eyes` colour in that pose's `talk.json`, or remove the eye from the list |
| Magenta edges around the character | Re-cut with `avatar_cut.py` (it keys and despills magenta), or ask the image AI for a flatter background |
| The character looks different from pose to pose | Use the same chat for every image and attach the same pose sheet again if it drifts |

---

## 14 · The tools

All of them ship in every skill's `references/shared/tools/`:

| Tool | What it does |
|---|---|
| `avatar_cut.py` | Cuts a pose sheet or a strip on magenta into transparent PNGs, with check sheets |
| `pose_canvas.py` | Puts one pose on a magenta square to upload to the image AI |
| `talk_pose.py` | One strip → a ready talking pose (base, patches, eyes, `check.png`) |
| `talk_strip.py` | The patch maker that `talk_pose.py` uses (manual mouth box) |
| `mouth_track.py` | Rhubarb + loudness → the 30 fps `c` / `o` / `u` track |
| `avatar_data.py` | All poses + the track → `data.js` for the page |
| `talking-avatar.js` | The drop-in avatar for a render page: poses, mouths, blinks, snapped pose switches |
| `render-film.mjs`, `mix.sh`, `check.sh` | Render the frames, mix voice + music + effects, check loudness and pace |
