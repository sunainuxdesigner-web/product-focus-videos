---
name: product-focus-reel
description: Make an Instagram reel (also Shorts or TikTok) for any product. The main format is a recurring character-skit series (two characters, a hook at frame 0, a dopamine loop of on-screen questions and answers, meaningful SFX, composed music, a real-product run and a comment-keyword CTA); it also covers founder talking-head reels, faceless explainers, numbered lists and real-moment customer reels. Uses the product's brand brain, the product-focus-strategy script sheet and the HTML → Playwright → ffmpeg pipeline. Use when asked for an Instagram reel, a short, a skit series, a character reel, a talking-head or faceless reel, or a reel for small-business owners, for any product.
---

# Instagram reel: a character-skit series (any product)

The main format is a character-skit series: a recurring cast in the customer's own world, where one character shows the other something, and **the real product is the answer**.

Read first: `references/shared/RULES.md`, `SHORT-FORM-CRAFT.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md`, and the product's filled **brand brain** (`BRAND-BRAIN-TEMPLATE.md`). With no brand brain, fill it with the founder first. For a new idea, write the script sheet with `product-focus-strategy` first.

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## Pick the reel family

| Family | When | Shape |
|---|---|---|
| **Character skit** (below) | A recurring cast in the customer's world | Hook → doubt → escalation → real product run → payoff → CTA |
| **Real moment** | A real customer moment the product catches (filmed with consent) | Moment → consequence → the real product flow → the payoff heard or seen → CTA. Every cut adds information |
| **Founder talking head** | The founders teach or tell a story | Hook (picture, title, voice aligned) → lock-in → body / re-hook → payoff → CTA. A new angle or location every few seconds, proof inserts, one highlighted caption word |
| **Faceless explainer** | An idea, no one on camera | Black or brand canvas, one simple animated icon per idea, a short sentence on top, calm voice ~140 wpm |
| **Animated explainer with a presenter** | Your cartoon avatar or a character explains the product, fast | Hook (payoff on frame 1) → 2–3 objections crossed out and answered with proof → how it works → "Comment [WORD]". Effects from `MOTION-EFFECTS.md`, something changes every second, lip-synced presenter (`product-focus-avatar`) |
| **Numbered list** | Tips, mistakes, "times when…" | Promise N → a visible counter or list that fills → deliver every item → recap. Not inside a skit |

All families share the format spec, the safe zone, the sound targets and the checks below.

## Decide the series (once, with the founder)

| Decision | Guidance |
|---|---|
| **Cast** | From the product's cast (`references/shared/CAST.md`; add or change characters with `product-focus-cast`). Default: two characters in the customer's world: a sceptic (owner, elder) and a believer (younger, quick). Approved art only. Commission or approve it once, then **never redraw**. Faces are clearly cartoon characters, never fake customers |
| **World and stage** | One recurring set (a shop, a counter) on a series colour stage. One accent colour for headline line 2; the CTA in the brand's CTA colour |
| **Language** | The customers' language (e.g. Hindi dialogue with Roman-Hindi subtitles for shop owners in India) |
| **Voice** | One TTS voice for both characters, shifted apart (elder about 1 semitone down; younger about 0.6 up and 6–9% quicker), or two voices. Chosen by the founder after an audition (`SOUND.md`) |
| **Keyword CTA** | "Comment [WORD]", which only works if the founders really send something and have a DM tool set up |

## The format spec

- **Size:** 1080×1920, 30 fps; safe zone x 60–1020, y 285–1635.
- **Length:** 27–42 s, one idea.
- **Product:** real captures or the app's own components only, with no badge words.

## The beat sheet

| Time | Beat | Screen | Sound |
|---|---|---|---|
| **0.0 s** | **Hook.** The believer's first line is the claim or the surprise | Both characters, the two-line headline, the first **open-loop pill** already on screen | First word at 0.0 s + low-passed `bass_drop` + soft `ding` |
| 0.5–4 s | The sceptic doubts | The first prop lands | `whoosh` + `thump` |
| 4–12 s | **List or escalation:** one real item per spoken word | Items pop in | A rising `pop` per item; `impact` + `chime_up` on the summary |
| every 3–6 s | **Loops:** a question pill opens, is answered 2–5 s later, then the next opens | "?" → "✓" pill | `pop(620)` open, `ding(88)` answer |
| 12–30 s | **The real product run**, step by step | Real screens in a phone; the tap lands on the real button; numbered chapter tags "01 ·" | `riser` → `click` per tap → `chime_up` on the payoff → `ding` on arrival; **the groove opens fully** |
| 30–36 s | **Payoff:** the sceptic gets it, with a joke | Sparkles, a tick, a count-up | `pop` / `ding` |
| last 3–4 s | **CTA:** "Comment [WORD]" | The CTA button slams in, a cursor clicks it, the logo + tagline | `impact`, `click` + `ding(96)`, the final `chime_up` |

**Loop rules:**

- frame 0 is complete;
- a question is open most of the time;
- something new every 2–3 s;
- numbered chapter tags;
- answer every question;
- re-hook every 5–8 s;
- end near frame 0 for an easy replay.

## Steps

1. **Idea:** one idea from the content plan, true in the product today (brain "LIVE today").
2. **Brief:** 6–9 short lines, 4 loops, chapter tags, the real screens needed, and the SFX moments. Use `references/templates/episode-brief.md`. **Founder's OK before voice** (credits).
3. **Voice:** one take per line, plus word timings.
4. **Capture** the real product screens. Look at a contact sheet.
5. **Build:** the spine (`speech.wav`, mouths, `timeline.json`, `.srt`) → the score at word times → the page → render → `references/shared/tools/mix.sh` with `MUSIC_DB=-20`.
6. **Check:** `references/shared/tools/check.sh X.mp4 3`, look at the frame sheet, transcribe the final mix, grep for banned words, write the real-product source list.
7. **Deliver privately:** `.mp4`, `-mobile.mp4`, `.srt`, `-cover.png`, plus the caption:
   ```
   [hook restated] / [the pain, owner's words] / [the after-state] / Comment [WORD] and we'll send you [real thing]. / 3–5 hashtags
   ```
8. **Log it** in the product's brain.
