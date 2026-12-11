# Product Focus Videos: everything in one file

Generated from `skills/`. Upload this to a chat that cannot load skills, then paste the prompt in START-PROMPT.md.


---

# Get started with Product Focus Videos

You've installed the skills (`./install.sh` or the one-line curl). Open **Claude Code** or **Codex** **inside your product's folder** (the repo of the app the videos are about), then paste one of the prompts below.

**Claude does the work itself:**

- reads your repo and live site;
- captures your real product;
- writes the script;
- generates the voices;
- composes the music;
- renders, checks and fixes.

**You answer a few questions once and approve at the points you choose.** Once you approve a video, its pattern is saved in `video-brain/STYLE-LOCK.md`, and every later video in that format follows it.

---

## 0 · Not installed yet? Let Claude install it

Open Claude Code (or Codex) in your product's folder and paste:

```
Install the Product Focus Videos skills from https://github.com/sunainuxdesigner-web/product-focus-videos
Run its one-line installer: curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash -s -- --yes --start none
Then tell me what it installed and which video tools are missing (and how to get them).
After that, use the product-focus-videos skill: read it, look at the product in this folder, and ask me your first questions before making anything.
```

If the `/product-focus-…` commands don't appear, restart Claude Code (`/exit`, then `claude`).

---

## 1 · The first prompt (use this once per product)

```
/product-focus-videos

Get ready to make videos for the product in this folder.
1. Read the product-focus-videos skill and everything in its references (rules, workflow, cast, craft, pipeline, sound, voices, skill map, templates).
2. Build the brand brain (video-brain/BRAND-BRAIN.md) from this repo and the live site [YOUR URL]: name and pronunciation, colours, fonts, logo, who it's for, what's LIVE today and what isn't. Never guess.
3. Check for video-brain/CAST.md (characters/mascots) and video-brain/STYLE-LOCK.md (approved patterns) and load them if they exist.
4. Find where the real product can be captured and test one screenshot.
5. Check the video tools and the voice options you can use (connector, API key or a free local voice).
6. Ask me the kickoff questions you can't answer yourself — in one message, with a suggested answer for each — including characters (do I have any, or should you create one?), voice, how much you should do on your own, and my credit budget.
Then reply "done" and ask which video to make first.
```

In Codex or another tool without slash commands, drop the first line. It starts with "Use the product-focus-videos skill." instead.

---

## 2 · Prompts for each kind of video

These work any time after the first prompt. Fill in the brackets, or leave them out and Claude will ask.

### 📱 Instagram reel / Short / TikTok

```
/product-focus-reel
Make an Instagram reel for [product] aimed at [who]. Family: [character skit with our cast / real customer moment / founder talking head / faceless explainer / numbered list — or suggest one]. Idea: [one line, or "suggest three"]. Language: [ ]. CTA: [Comment WORD / follow / link].
Ask me anything the brain, cast and style lock don't answer, then build it, self-review it, and send me v1.
```

### 🎬 Product video

```
/product-focus-product-video
Make a [30 / 60 / 90] s product video for [product] showing [feature or flow], with [customer type] as the hero. Cuts: [16:9 + 9:16]. Voice: [narrator / founder / cast character / none]. End card: [URL or QR].
Only the real product on screen. Ask what's missing, then build, self-review and send me v1.
```

### 📈 Investor video

```
/product-focus-pitch
Make an investor video for [product]: [a 75–90 s cold-email cut / a full 2–4 min film]. Founders: [names and roles], raw takes in [folder] (or write us a shot list). Numbers we can show, with sources: [ ]. Ask: [show it or not].
Founders open it, hook in 30 s, close on "Let's talk". Ask what's missing, then build it.
```

### 💼 Founder video for LinkedIn / X

```
/product-focus-linkedin-x
Make a founder video for LinkedIn and X about [story or lesson] — [Day N of our series / a one-off]. Footage: [folder], or write us a shot list and we'll record it. Write the post text too.
```

### ✂️ Edit our raw founder footage

```
/product-focus-founder-edit
Edit the raw footage in [folder] into [a 60 s founders reel / a LinkedIn episode / an insert for the investor video]. Keep: [lines]. Cut: [anything]. Transcribe everything first and show me the chosen lines before cutting.
```

### 🧠 Plan first (ideas, hooks, scripts, a series)

```
/product-focus-strategy
Plan a [reel series / content month / launch] for [product] aimed at [who]. Give me 3 series ideas, 3 hooks each, and a full script sheet for the best episode. Nothing rendered yet.
```

### 🧑‍🎨 Your own cartoon avatar (from one photo)

```
/product-focus-avatar
Turn me into a talking cartoon presenter for [product]. Ask me your questions first. Give me the prompts one at a time: the 8-pose sheet (outfit: [a plain t-shirt in our colour]), then the mouth reference, then one talking strip per pose; I'll make them in [ChatGPT / Gemini / Canva] and save them. Then make every pose talk, lip-sync my lines in the [voice] voice, add blinks, and make a 40–50 s animated explainer reel: the payoff on frame 1, open loops, "Comment [WORD]" at the end. Show me 6 stills before the full render.
```

Every prompt for the image AI, step by step with examples: [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).

### 🤳 UGC video (creator style)

```
/product-focus-ugc
Make a UGC-style video for [product] for [audience]. Ask me your questions first: which way (my cartoon avatar, an AI creator through my [provider] key, or me on camera), the hook, the voice and the budget. Write 40 hooks and pick the best 5. Keep it a demo, never a testimonial.
```

### ⚡ One prompt for a fast animated reel

```
/product-focus-reel
Make a 9:16, 40 s animated explainer reel about [product] for [audience], presented by [my avatar / a character / no presenter]. Hook: [the payoff in one line], on screen from frame 1. Then 2–3 doubts crossed out and answered with proof, how it works, and "Comment [WORD]" (+ [link] on the last frame). Effects from MOTION-EFFECTS.md, something changes every second, a ducked 120 bpm bed with one sound per event, −14 LUFS. Ask me your questions first, and show me 6 stills before the full render.
```

---

## 3 · Characters and mascots

Characters are saved per product in `video-brain/CAST.md`. Every video uses the cast of the product it's for, and casts never mix between products.

**No characters yet?** Claude asks: *do you already have characters or a mascot? If not, do you want one?* Answer with one of these:

- "No characters": nothing is added.
- "We have them, files are in [folder]": your art is used as it is, never redrawn.
- "Create one for us: a [kind], [personality]": Claude designs three original options in code, you pick one, then it makes poses, a voice audition and a screen test.
- "Not sure": you get three ideas to pick from.

### Add a character (the first one, or another one later)

```
/product-focus-cast
Add a character for [product]: [name], a [kind: cartoon person / animal / 3D mascot / object] who is the [sceptic / believer / guide / narrator]. Art is in [folder] — or create an original one for us (show me three designs first). Audition 2–3 voices for them within [credit budget], then make a 10–15 s screen test with the rest of the cast and the real product.
```

### Use the cast in a video

```
/product-focus-reel
Episode [N] of [series] with [character A] and [character B] from the [product] cast: [situation]. Follow the style lock.
```

**Several products, each with its own mascots:** start every request with the product name, for example "For [product B], …". Claude loads only that product's brain, cast and style lock.

---

## 4 · Improving and locking

```
v[N] notes: [what's wrong, in your words]. Fix these, self-review again, and send v[N+1] with a one-line changelog.
```

```
Approved. Lock this as the pattern for [format/series] in video-brain/STYLE-LOCK.md and use it for every future [format] video.
```

```
Change the lock: [value] → [new value], because [reason]. Apply it from the next video on.
```

---

## 5 · A video you like ("make one like this")

```
Analyse this video for structure, pacing and sound only — not its footage, music or look: the hook (frame 0, first words, time of the first word), the beat sheet with timestamps, cuts a minute and the longest still stretch, the music and its level, every sound effect and what it marks, the voice, and the CTA. Then tell me the one or two techniques worth using for [product], write the brief, and wait for my OK. Keep the analysis private and delete any download afterwards.
```

---

## 6 · In a chat without skills (claude.ai, ChatGPT, Gemini …)

Upload `PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`, your brand files, product screenshots or recordings, and any founder footage. Then paste:

```
You're my video producer for [product]. Read every attached file fully: PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md holds the playbooks, rules, workflow, cast guide, craft, pipeline and templates. Fill the brand brain from my files and ask me the kickoff questions in one message with suggested answers. Only the real product from my screens, never drawn; no demo/sample/preview/example/illustration wording; never "pitch" on screen; never post. If a pipeline tool isn't available here, say what you can do instead. Reply "done" with your questions.
```

---

## Which command for which video

| You want | Claude Code | Codex / others (say) |
|---|---|---|
| Not sure, or start here | `/product-focus-videos` | "Use the product-focus-videos skill …" |
| Ideas, hooks, scripts, a series | `/product-focus-strategy` | "Use product-focus-strategy …" |
| Reel, Short, TikTok | `/product-focus-reel` | "Use product-focus-reel …" |
| Product or launch video | `/product-focus-product-video` | "Use product-focus-product-video …" |
| Investor video | `/product-focus-pitch` | "Use product-focus-pitch …" |
| LinkedIn / X founder video | `/product-focus-linkedin-x` | "Use product-focus-linkedin-x …" |
| Edit raw founder footage | `/product-focus-founder-edit` | "Use product-focus-founder-edit …" |
| Add or change a character | `/product-focus-cast` | "Use product-focus-cast …" |
| My cartoon avatar from a photo | `/product-focus-avatar` | "Use product-focus-avatar …" |
| A UGC / creator-style video | `/product-focus-ugc` | "Use product-focus-ugc …" |

**Always true:**

- only your real product on screen;
- no "demo / example" labels;
- nothing is posted or committed unless you ask;
- credits are spent only within your budget;
- **it always asks you a few questions before making anything,** in Claude, Codex or any other tool, and makes what your answers say.


---

---
name: product-focus-videos
description: One combined video skill for any product. It asks a few kickoff questions, then makes the video itself and routes to the right format: strategy (hooks, scripts, series), Instagram reels (character skit, real moment, talking head, faceless, list), LinkedIn and X founder videos, investor videos sent by email, real-product videos, founder footage edits, and the character/mascot cast. It carries the shared rules (only the real product, no demo wording, a hook at frame 0, the dopamine loop, composed sound at −14 LUFS), the workflow (ask → build → self-review → founder rounds → style lock so approved videos set the pattern), the code pipeline with portable tools and the map of installed skills. Use for any video, reel, short, film or edit request for any product, or to get started with a new product.
---

# Video studio (any product, all formats)

## Get ready (first message in a new chat)

1. **Find or create the product's brand brain.** Look for `BRAND-BRAIN.md` (or a `video-brain/` folder) in the product repo. If none exists, copy `references/shared/BRAND-BRAIN-TEMPLATE.md`, fill in what the repo, the live site and the founder's files show, and **list every blank as a question for the founder**. Never guess a colour, a number, a role or a live feature.
2. **Read** `references/shared/RULES.md`, `WORKFLOW.md` (how every video is made), `CAST.md` (characters), `MOTION-EFFECTS.md` (effects, sound events, pace check), `SHORT-FORM-CRAFT.md`, `PIPELINE.md`, `SOUND.md` and `SKILL-MAP.md`. Load the product's `video-brain/CAST.md` and `video-brain/STYLE-LOCK.md` if they exist.
3. **Check the tools:** ffmpeg, Node + Playwright + Chrome, a Python venv (numpy, scipy, soundfile, Whisper), and TTS access. Ask before installing anything.
4. **Always ask before making anything.** Every new request, in any tool (Claude, Codex or another), starts with a few questions, and the output follows the answers. **Ask the kickoff questions** (`WORKFLOW.md` §1A, plus §1B for the format once it's known) that the brain doesn't answer yet. Ask them in one message, with a suggested answer for each.
5. **When ready, reply "done"** with what you found, then ask which video to make first. From the request on, follow `WORKFLOW.md`: build, self-review, founder rounds, then lock the approved pattern. Do the work yourself (captures, voice, music, render, checks); stop only at the gates the founder chose.

## Route the request

| Request | Format | Playbook |
|---|---|---|
| Reel ideas, hooks, a script, a series plan, a caption, "why did this lose viewers", review a cut | Strategy | `references/formats/strategy.md` (then the format below) |
| Instagram or Shorts reel, a skit, a character series, a talking-head or faceless reel, a reel for customers | Reel | `references/formats/instagram-reel.md` |
| LinkedIn video or post, X clip or thread, build in public, "Day N" | Founder series | `references/formats/linkedin-x.md` |
| Investor video, "pitch video", VC email video | Investor video | `references/formats/pitch.md` |
| Product, explainer, feature, launch or SaaS demo video | Product video | `references/formats/product.md` |
| "Edit our raw footage", a founders reel, add a new take | Founder edit | `references/formats/founder-edit.md` |
| Add, change, voice or retire a character or mascot | Cast | `references/formats/cast.md` |
| "Make me a cartoon", use my photo or avatar, a talking presenter, an animated explainer with my character | Avatar | `references/formats/avatar.md` |
| UGC, a creator-style video, an AI creator or actor ad, "a person talking about my product" | UGC | `references/formats/ugc.md` |

**Cross-references:** where a playbook names another skill (`product-focus-founder-edit`, etc.), read the matching file in `references/formats/`. Every `references/shared/...` path is in this skill's own `references/shared/`.

If it's unclear, ask **which platform and who will watch it**.

## How the formats differ

| | Instagram reel | LinkedIn / X | Investor | Product |
|---|---|---|---|---|
| Audience | Customers (e.g. owners) | Founders, operators, investors | Investors, cold | Everyone |
| On screen | Characters + real product | Real founders + real customers + real product | Founders, real footage, real product, narrator | Real product (+ a story told in words) |
| Voice | A TTS character voice (chosen) | The founders' own | Founders + warm narrator | A chosen product voice |
| Length | 27–42 s | 30–90 s | 75–90 s cold / up to about 3:30 | 20–90 s |
| Sound | Groove + dense meaningful SFX | Quiet, series bell | Score, card pops, sting | Minimal groove, about 8 SFX |
| CTA | "Comment [WORD]" | "Follow for Day N+1" | "Let's talk" | URL + QR |

## Always

- **Only the real product,** shown live as it works today.
- **No demo, sample, preview, example or illustration wording;** never "pitch" on screen.
- **A hook at frame 0** with picture, title and voice on the same idea; the lean inside 3 s; something new every 2–3 s; every cut adds information; loops answered; one CTA.
- **One or two techniques per video,** chosen on purpose; never every trick at once.
- **The brand from the brain only.**
- **Composed music and SFX;** −14 LUFS.
- **Checks:** `references/shared/tools/check.sh`, a transcript, banned words, the real-product list.
- **Never post or commit** unless asked; ask before downloads or spending credits; keep private data private; log every video in the brain.

**Templates** (`references/templates/`): `script-sheet.md`, `series-plan.md`, `episode-brief.md`, `video-brief.md`, `style-lock.md`. **Tools** (`references/shared/tools/`): `render-film.mjs`, `mix.sh`, `check.sh`, `synth_kit.py`, `sfx_kit.py`, `distractatron.py`, `avatar_cut.py` (pose sheet or strip → transparent poses), `pose_canvas.py` (a pose on magenta, to upload), `talk_pose.py` (a talking strip → base pose, mouth patches, eyes, check image), `talk_strip.py` (the patch maker), `mouth_track.py` (Rhubarb + loudness → 30 fps mouth track), `avatar_data.py` (poses + track → `data.js`), `talking-avatar.js` (drop-in talking avatar for a page), `mouth_fit.py` (older fallback: one mouth strip fitted onto many poses).


---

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


---

---
name: product-focus-linkedin-x
description: Make a founder-led LinkedIn or X video for any product, plus its post text. Real founders, real customer conversations and the real product, in English, with captions, a numbered series ("Day N of 10"), calm sound and a "Follow for Day N+1" CTA. Use when asked for a LinkedIn video or post, an X (Twitter) clip or thread, a build-in-public series, or a founder episode, for any product.
---

# LinkedIn and X: a founder-led series (any product)

Instagram reaches customers. LinkedIn and X reach **founders, operators, investors and partners**. So these videos are founder-led, in English, with real people and the real product, calmer sound, and a quiet CTA.

Read first: `references/shared/RULES.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md` and the product's **brand brain** (people and roles, exact wording).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## The format spec

| | LinkedIn | X |
|---|---|---|
| Size | 1080×1920 master (faces and text in y 285–1635); 1:1 if asked | The same master, or a 16:9 cut for landscape clips |
| Length | 30–90 s | 15–45 s product clips (up to 2:20) |
| People | **Every founder** in every episode, with the exact role cards from the brain | Founders or the product |
| Captions | Burned in (1–2 words on key moments) + `.srt` uploaded | Burned in (autoplays muted) |
| Sound | The voice leads; quiet bed (−20 dB) or none; 1–8 SFX a minute: a **series bell** (one note higher each episode), a payoff ding, the CTA click | Same |
| CTA | Brand-colour button **"Follow for Day N+1"**, clicked, plus a teaser | A reply question or "follow the build" |
| Posting | One fixed evening slot that also hits US and UK mornings | 2–3 posts a day: a clip, a lesson or number, replies |

## The episode shape

1. **0 s:** a real moment, as the hook (a line from a customer conversation), with a 1-line card. No logo first.
2. **About 5 s:** the series ident: the founders in a split screen, "Day N of 10", the bell. Identical every episode.
3. **Founders' intro** with role cards (short after Day 1).
4. **One story, one lesson:** real footage → the real product moment that answers it. Each chapter gets a spoken question intro.
5. **The founders' closing line** (the brain's), then the logo, tagline, clicked CTA, QR and tomorrow's teaser.

## The post text

```
[Hook line 1 ≤ 12 words: the moment]
[Hook line 2: the twist]    ← these two show before "…see more"

[2–4 short lines: the real story]
[The lesson, in global terms: "in Bangalore, London or New York"]
We're [founders], building [product]. [What this series is.]
Day N of 10. Follow along 👇
[A question anyone can answer]
#3–5 tags
```

Also deliver:

- the first comment (context plus a teaser);
- a co-founder's repost line;
- two alternative hooks;
- for X, a 1–3 post thread with the clip.

**No link in the LinkedIn post** (put it in a comment, on the last day).

## Build and check

- **Real footage:** follow `product-focus-founder-edit`.
- **Product clips:** real captures framed with `stageshow`, motion with `animate`/`choreograph`.
- **Mix:** `references/shared/tools/mix.sh` (`MUSIC_DB=-20`).
- **Check:** `references/shared/tools/check.sh X.mp4 3`, a transcript, every founder present with correct roles, the series ident matching, banned words, the real-product list.
- **Deliver privately; never post.** Log it in the brain.


---

---
name: product-focus-pitch
description: Make an investor video for any product, sent cold by email, LinkedIn or WhatsApp. The founders open it in person, the investor is hooked in 30 s, the whole idea lands in 90 s, every chapter opens with a spoken question, the product shown is real, and it closes on a "Let's talk" CTA. Never says "pitch" on screen. It covers editing new founder recordings into an existing film. Use when asked for an investor video, pitch video, VC email video, or a new version of one, for any product.
---

# Investor video (any product), never called a "pitch" on screen

These lessons come from eleven versions of one startup's investor film. The bar: "The first 10 seconds are very crucial. The excitement shouldn't get dropped." The investor should **feel the problem and feel the solution**, and want to replay it.

Read first: `references/shared/RULES.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md` and the **brand brain** (sourced numbers, roles, live versus roadmap).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## Two cuts (ask which one)

- **Cold cut, 75–90 s:** team, problem, product, why now, market and the ask, all inside 90 s.
- **Full film, up to about 3:30:** chapters with detail, for investors who ask for more.

## The structure

| | Chapter (tag top-left) | Content |
|---|---|---|
| 0:00 | Opener | Logo + name (as pronounced) + tagline, about 3 s |
| 0:03 | **01 The founders** | The founders' real take: names, cities, **who handles what**, "Together we are building X." Role cards from the brain |
| | 02 The problem | Real footage: a customer or owner saying the pain in their words; one sourced number |
| | Bridge | "To solve this problem, we are building X." |
| | 03 The product | The **real** product in a real device frame, the core flow end to end, the tap on the real button |
| | 04 Why now · 05 Market · 06 Business model | Every figure sourced; real pricing |
| | 07–08 Inside the product | Real owner or admin screens |
| | 09–13 What's next · Growth · Moat · Competition · Go-to-market | Roadmap **labelled as roadmap** |
| | 14 The team · 15 Mission · 16 The ask | |
| end | Close | The founders' line → logo, tagline, **"Let's talk"** button clicked, email, QR, a two-note sting |

## Rules specific to investors

- **Never say "pitch", "pitch deck" or "pre-seed pitch".** No demo, sample or illustration wording.
- **Every chapter opens with a spoken question** ("So how big is this?").
- **A warm, human narrator** for the connecting lines (ask the founder which voice; a good free option is a Kokoro blend, 55% `af_kore` + 45% `af_aoede`); the founders' own voices for their parts.
- **Real human photos only;** no avatars or initials.
- **No traction, customers or revenue the brain can't source.**
- **Attention:** a new visual every 2–3 s. `distractatron.py X.mp4 5`; explain any longer stretch.

## Editing new founder recordings into an existing film

1. **Process the raw takes** with `product-focus-founder-edit` (intake, transcript, line choice, colour, audio).
2. **Insert the lines into the speech spine,** each levelled to −16 LUFS.
3. **Shift only what follows;** keep every other chapter's frames identical.
4. **Re-compose the score on the new timeline,** so the music stays in sync. Never stretch the old mix.
5. **Prove it:** a side-by-side frame sheet of old and new at matched moments shows only the intended changes. The founder's rule: "Let the video be the same. Just do the specific changes."

## Delivery

- **Files:** 1920×1080 `.mp4` + `-mobile.mp4` (under about 25 MB for email) + a thumbnail (founders + logo) + a 3-line email body for the founder to send.
- **Checks:** `references/shared/tools/check.sh X.mp4 5` + a transcript (narrator, names, roles, the product name's pronunciation) + a banned-word grep.
- **Then:** a notes file ("What changed / Checks run / Rebuild") and a log entry in the brain.

## Application videos (e.g. YC)

A "founders talking" video is **never produced or edited**: one minute, all founders, no demo. Only a separate demo video may be made.


---

---
name: product-focus-product-video
description: Make a product video for any product: an explainer, feature, launch or SaaS demo video that shows only the REAL product (captured from the running app or rendered from its own components), told as a short story with stakes, in 16:9 and 9:16 for LinkedIn, Instagram, YouTube, X, the website and WhatsApp. It covers choosing the product voice, capture, framing with the installed motion skills, sound and checks. Use when asked for a product video, explainer, how-it-works clip, feature video or launch video, for any product.
---

# Product video (any product): real product, told as a story

**Strict rule:** every screen is the real product. No mockup generator, no faux UI, no unreleased feature shown working. Framing around a real capture (a device, browser chrome, a cursor, a zoom) is fine.

Read first: `references/shared/RULES.md` (rule 0), `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md` and the **brand brain** ("LIVE today", "NOT live", the voice).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## Step 0 · The voice

If the brain has no product voice yet, run the audition in `SOUND.md` (ask before spending credits) and let the founder choose. Never pick silently, and never borrow a character voice from the reel series.

## Step 1 · A story, not a feature list

- **Stakes, with a character:** "Priya's café served 300 happy customers this week. Three left a review. All three were angry." The character is plainly a story, never a testimonial, and the story's numbers are never presented as product results.
- **A twist:** the real cause.
- **The persona and the drop:** "Hi, I'm [product]." The beat drops.
- **The user's side,** then the owner's or admin's side: real screens, one focal component per shot.
- **Payoff:** what the user can now do. Only claims the product supports.
- **Vision:** "Every [ICP] has a Priya."
- **CTA:** what to do, where (URL), a button in the CTA colour and a real QR.

**What failed in earlier product films:**

| Failed | Instead |
|---|---|
| A feature list | A character with stakes |
| A cut every 1–2 s | Held shots of 5–6 s with slow drift |
| Dense edge-to-edge screenshots | One component, whole, with margins |
| A whoosh on every cut | About 8 SFX in 50 s |
| A busy beat | A minimal groove about 10 dB under the voice |

## Step 2 · Capture the real product

- **Use the app's sample workspace or local dev,** with Playwright (`playwright-cli` skill or a capture script) at device resolution, with `page.setDefaultTimeout(5000)`.
- **Hide or crop badges** like "demo" and "preview", but never paint over UI text.
- **Never capture real customer data.**
- **Record each capture:** file, date or commit, the claim it supports.
- **A needed screen doesn't exist?** Stop and ask.

## Step 3 · Frame and animate (installed skills)

| Job | Skill |
|---|---|
| Device or browser frame, cursor walkthrough, bento of real screens | `stageshow` (framing only, never its faux UI) |
| An element's entrance, press or highlight | `animate` |
| Tap → state change → result sequences | `choreograph` |
| Premium polish and a strict review | `emil-design-eng`, then `review-animations` |
| Springs, momentum, depth | `apple-design` |
| Fill a still gap | `find-animation-opportunities` |
| Remotion (only if asked) | `remotion-best-practices` → `remotion-create` / `remotion-markup` / `remotion-captions` / `remotion-render`; check `remotion-license` |

- **The tap lands on the real button,** and the screen changes on that frame.
- **No visible loading waits.**

## Step 4 · Cuts

- **16:9 1920×1080 master:** LinkedIn, YouTube, the website. Keep core cards centred for a 9:16 crop.
- **9:16 1080×1920:** Reels, Shorts, X. Safe zone y 285–1635; burned captions.
- **An 8–12 s "one feature, one tap" moment.**
- **A `-mobile.mp4`** for WhatsApp.

## Step 5 · Sound

The voice leads. A minimal groove (`MUSIC_DB` about −16), silence before the CTA, about 8 SFX with fixed meanings (`SOUND.md`), and the product's own UI sounds where they're real.

## Checks and delivery

- **Run** `references/shared/tools/check.sh X.mp4 3`, look at the frame sheet, transcribe the final mix, and grep for banned words.
- **Write the real-product source list.**
- **Deliver every cut privately,** with a notes file and a brain log entry. Never post.


---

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


---

---
name: product-focus-strategy
description: Plan and write short-form video for any product before anything is rendered. It covers the content plan and series design, hooks (picture, title and voice aligned at frame 0; context, lean, snapback), scripts in a proven structure (story arc, lock-in zone and re-hooks, open loops, dopamine loop, branded story, sell the after), a timecoded script and cut list, captions without AI-sounding words, one CTA, a hook A/B test plan, retention-curve diagnosis and a quality gate. Built from a line-by-line and frame-by-frame study of 26 top reels about making reels. Use when asked for reel ideas, hooks, a script, a series, a caption, a content calendar, to review or critique a cut, or to work out why a video lost viewers, for any product and any short format (Reels, Shorts, TikTok, LinkedIn, X).
---

# Video strategy: ideas, hooks, scripts, series and review (any product)

This skill decides **what to make and what to say**. The format skills (`product-focus-reel`, `product-focus-linkedin-x`, `product-focus-pitch`, `product-focus-product-video`, `product-focus-founder-edit`) decide **how to build it**. Use this first for any new idea, then hand the script sheet to the format skill.

Read first: `references/shared/SHORT-FORM-CRAFT.md` (the rules), `references/shared/RULES.md` (always wins) and the product's filled **brand brain** (`references/shared/BRAND-BRAIN-TEMPLATE.md`). With no brand brain, fill it with the founder first. **Never invent a feature, number, customer or result.**

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## 1 · Position the product for short video (once per product)

Write these into the brand brain:

- **Who watches** (one sentence: the role, the moment in their day, what they distrust).
- **The after:** what their day looks like once the product is in it. Sell this, not the feature list.
- **The one honest sentence** of what the product does, in the customer's words.
- **Never say or imply:** the claims the product can't back, platform policies it must not appear to break, and anything not live today.

## 2 · Design two or three series

Use `references/templates/series-plan.md`. Each series has a name and a number, one repeatable shape (one moment, one action, one payoff), a recognisable look and end card, and a reason to come back ("Part 3 on Thursday"). Check it against the six series attributes in `SHORT-FORM-CRAFT.md` §6. **Change the situation and the hook each episode, not just the caption.**

## 3 · Write one episode

1. **One idea, true today.** Check the brain's "LIVE today" list.
2. **Pick the structure** from `SHORT-FORM-CRAFT.md` §2 that fits the idea (a story → story arc; a how-to → script format; a list → numbered list with counter; a product film → branded story or sell the after). Don't force a numbered list into a skit.
3. **Write three hooks** using §1 (context + lean + optional snapback), each with its frame-0 picture, on-screen title and first spoken words saying the same thing. Pick two to test.
4. **Write to the ear,** at the format's pace (teaching 200–260 wpm, calm explainer or story ~130–160, a skit as the characters talk). Every sentence causes the next. Strip AI-sounding words (§7).
5. **Place loops and re-hooks:** a lock-in promise in the first ~8 s for anything over 25 s; a re-hook or open loop every 5–8 s; every loop answered before the CTA.
6. **Choose one or two techniques** from `SHORT-FORM-CRAFT.md` and write down exactly how each changes this video. Don't stack every trick.
7. **One CTA,** aligned with the body, and confirm who will deliver it (a keyword CTA needs someone replying).
8. **Fill the script sheet** (`references/templates/script-sheet.md`): timecodes, voice line, on-screen title, picture and its real source, sound cue and its meaning, and what new information each cut adds.
9. **Write the caption:** the hook restated, the pain in the customer's words, the after, the one CTA, 3–5 hashtags.
10. **List the claims** in the video and how each was verified (seen in the live product, a sourced number). Anything unverified is cut.

**Get the founder's OK on the script sheet before recording voice or spending credits.**

## 4 · Review a cut (or diagnose a published one)

- Run the quality gate in `SHORT-FORM-CRAFT.md` §9 and report pass or fail per line, with the timecode of each problem.
- For a published video with analytics, read the retention curve with §3: an early drop is the hook, a slow middle decline is the build-up, a late cliff is the payoff. Propose one change per problem.
- **Hook tests:** keep the body identical and swap only the first 3–5 s. Judge on 3-second hold and completion first, then qualified replies (the right people asking for the thing), then clicks. Never on views alone.

## Outputs

- A series plan (once), a script sheet per episode, two hooks, the caption, the claims list, and the test plan.
- Then hand off to the format skill to build. Log every decision and every delivered video in the product's brain.


---

---
name: product-focus-cast
description: Set up and manage a product's recurring video characters and mascots (the cast) for any product. It adds a character (interview, art check, voice audition, screen test, approval), edits or retires one, keeps one cast per product so mascots from different products never mix, and handles edge cases (solo mascot, three or more characters, silent or 3D mascots, multiple languages, a character joining mid-series, missing art, voice unavailable). Use when asked to add, create, change, voice, retire or list a character, mascot, host or duo for videos or reels, or before the first character video of a product.
---

# Video cast: characters and mascots (any product)

Read `references/shared/CAST.md` (the rules, the entry format and the edge cases), `references/shared/RULES.md` and the product's brand brain first.

## Start

1. **Which product?** Ask it if there's more than one product or it isn't obvious from the folder. Load that product's `video-brain/CAST.md`. If there isn't one, create it from the entry format in `CAST.md`.
2. **What's the job?** Add, edit, audition a voice, retire, list, or prepare the cast for a series.

## No characters yet? Three ways in

If the cast is empty, ask once: **"Do you already have characters or a mascot? If not, do you want one: no characters, Claude creates an original one, or suggest some?"** Follow the table in `CAST.md` → "Three ways to get a character".

- **Claude creates one:** ask the four quick questions (kind, job, personality, audience). Then draw three original directions as layered SVG rigs in the product's colours, show them on a sheet, refine the chosen one into three poses with blinks and lip-sync mouths, and save it to `video-brain/cast/<id>/`.
- **They have one:** collect the files and check them.

Either way, finish with the voice audition, the screen test and approval, below.

## Add a character

1. **Interview the founder** with the eight questions in `CAST.md` → "Adding a new character". Ask them in **one message**, with a suggested answer for each. Use the tool's question UI if there is one.
2. **Check the art.**
   - List the files and the poses and expressions available.
   - Check transparent edges on a light and a dark stage.
   - List missing poses as a request. **Never draw or AI-generate the character** unless the founder chose "create one" and approves the result.
   - **If Claude is creating the character,** this step is the three-direction sheet → the founder picks → three poses.
3. **Audition the voice.**
   - Generate the same 1–2 lines in 2–3 candidate voices (`SOUND.md` → voices). For a two-character duo on one voice, also try the pitch and speed split.
   - Say the credit cost first and keep inside the budget the founder set.
   - Send the takes, and lock the founder's choice into the entry.
4. **Screen test (10–15 s).**
   - The new character next to the existing cast at final size, one line each, and a moment with the real product where the cast shrinks to the corners.
   - Render, run `tools/check.sh`, and look at the frame sheet yourself before showing it.
5. **Get approval.** The founder approves → `status: active`. Log the decision in the brain and add the character to the series' `STYLE-LOCK.md`.

## Edit or retire

- **Edit:** change only the field asked. A voice or look change on an active character needs the founder's explicit OK and a new screen test. Old episodes are never re-voiced.
- **Retire:** set `status: retired` with the date and reason, and keep the entry. Remove the character from upcoming briefs only.

## Before any character video

Every format skill does this before scripting:

1. Load the product's cast and use only `active` characters.
2. Use each one's locked voice, art, size and position, from `STYLE-LOCK.md` if the series has one.
3. Give every line a speaker id.
4. Keep the real product as the hero.


---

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


---

---
name: product-focus-ugc
description: Make UGC-style (user-generated content) short videos for any product, three ways - a talking cartoon avatar made from your own photo (free, all in code), an AI creator video through a connected image/video API such as Higgsfield (budgeted, key never shown), or you on camera with a shot list Claude edits. It asks questions first, writes 40 hooks, picks the best, and keeps every video a demo, never a fake testimonial. Use when asked for UGC, a creator-style video, an AI influencer or AI actor ad, "a person talking about my product", or a talking-head ad, for any product.
---

# UGC videos (any product)

Read `references/shared/RULES.md`, `WORKFLOW.md`, `SHORT-FORM-CRAFT.md`, `MOTION-EFFECTS.md` and `SOUND.md` first, and the product's brand brain.

## Ask first (always, before any output)

One message, a suggested answer for each, skipping what the brain already answers:

1. **Which way?** **A · your cartoon avatar** (free, recommended to start), **B · an AI creator** through a connected API (costs credits), or **C · you on camera** (a phone is enough).
2. **Product, audience and the one action** (comment a keyword, follow, visit a link).
3. **Platform and length** (9:16, 20–45 s; language of voice and captions).
4. **Voice:** your own, a TTS voice from `voices.json`, or (route B) the provider's.
5. **For B:** which provider is connected, and the **maximum spend** for this video. For C: when you can record.
6. **How much I do alone** (full auto / script gate / every step).

## The rule that never bends: a demo, never a testimonial

The person (cartoon, AI creator or you) **shows and explains** the product. They never claim to be a customer, never invent results, reviews or "I made ₹X with this". An AI person posing as a real customer is a fake review in law in many countries. Disclose AI people where the platform asks (e.g. an "AI-generated" label).

## Hooks

Write **40 hooks** in four groups of ten (a surprising result, a problem in the viewer's words, a "you're doing it wrong", a before → after). Score them against `SHORT-FORM-CRAFT.md` §1 and show the best 5 with your pick. The hook is on screen as text from frame 1, in first person and present tense, and the payoff is visible in the first frame.

## Route A · Your cartoon avatar (free)

Follow `product-focus-avatar`. It's the cheapest way to a consistent "person" who can make a video a day.

## Route B · An AI creator (connected API)

Works with any image + image-to-video provider the tool can call (Higgsfield is one; others work the same way).

1. **Key:** read it from an environment variable the user set (e.g. `HF_KEY`). **Never print it, echo it, log it or write it to a file.** If it's missing, tell the user how to set it in their own terminal.
2. **Read the provider's docs** (their `llms.txt` or API reference) for current model names, sizes and prices. Don't trust remembered prices.
3. **Cost first:** list every call (images, clips, seconds, resolution) with the price, and the total. Wait for OK. Draft at the cheapest resolution (e.g. 480p) and upscale only the approved take.
4. **Creator:** generate 4 creator options from a short description (age range, style, setting). The user picks one; lock that reference image.
5. **Frames:** for each beat of the script, make an image-to-image frame from the locked reference: same face, new room, outfit or gesture, and "no text, no captions" in every prompt.
6. **Clips:** image-to-video, 9:16, about 5 s each, one beat per clip. Check face consistency across clips; reject drift.
7. **Assemble** in the pipeline: clips as video layers on the HTML page, word-timed captions, real-product inserts, SFX and music, `mix.sh`, `check.sh`.

## Route C · You on camera

1. Write a **shot list**: the hook line to camera (first 2 s), 3–5 short takes, and B-roll of the real product.
2. Recording tips: phone at eye level, window light in front, 2 takes of every line, 2 s of silence before and after.
3. Edit with `product-focus-founder-edit` (word-boundary cuts, captions, real-product inserts).

## Every route

- **The real product** appears as it works today (captures, not mock screens).
- **Pace:** something changes at least every 1–2 s; the first 2 s are never still (`check.sh video.mp4 1`).
- **Safe zones:** nothing important in the top 220 px, the bottom 420 px or the right-hand icon column.
- **Test like a scientist:** if more than 60% skip in the first 2 s, change only the first 2 s and post again. Never repost the same body unchanged.
- Log the video, the spend and the hook results in the brain.


---

<!-- file: shared/BRAND-BRAIN-TEMPLATE.md -->
# Brand brain: fill this in once per product (the video skills read it before every video)

Save the filled copy in the product's repo, as `video-brain/BRAND-BRAIN.md` (the folder every skill looks in), and point the skills at it. **Anything left blank is a question for the founder, never a guess.** One brain per product. Never reuse another product's values.

## 1 · Product truth

- **Product name**, how it's **written**, and how it's **said** (pronunciation for TTS: spell it the way it sounds if the voice gets it wrong):
- **One-line promise** (the after-state for the customer, not a feature list):
- **Tagline used in videos:**
- **Who it's for** (the ICPs, in priority order):
- **Where the real product lives:** live URL, sample/demo workspace URL, local dev command, repo path:
- **What is LIVE today** (date checked, commit). Only these may be shown working:
  - …
- **What is NOT live** (never show as working; label as roadmap if mentioned at all):
  - …
- **Claims we must never make** (legal or platform policy, e.g. review gating, fake reviews, rankings):
- **Price and trial** (exact, with source page):
- **Numbers we can quote, each with its source** (market size, traction). No source, no number:

## 2 · People

| Name | Role on screen (exact wording) | Appears in videos? | Notes (how to recognise them in footage) |
|---|---|---|---|

- **People never shown:**
- **Who may be named or tagged** (consent on camera):

## 3 · Brand

- **Colours** (exact hex): canvas / text / brand / CTA / accent / dark stage (if any):
- **Fonts** (headings, body) and where the font files are:
- **Logo files** (the current one only) and any **retired logo** that must never appear:
- **Motion tokens** (durations, easing), if the product has a design system:
- **Design-system source of truth** (file paths):

## 4 · Words

- **Banned on screen and in voice** (default: demo, sample, practice preview, example, illustration; add more):
- **Words for investors only / never for investors:**
- **Languages** per platform:

## 5 · Formats and voices

| Format | Platform(s) | Audience | Language | Voice (provider + voice_id + settings) | Characters (ids from `video-brain/CAST.md`) | CTA (exact words) |
|---|---|---|---|---|---|---|
| Short reel | Instagram / Shorts | | | | | |
| Founder video | LinkedIn / X | | | founders' own voices | | |
| Investor video | email / LinkedIn | | | | | "Let's talk" |
| Product video | everywhere | | | **choose and record here** | | |

## 6 · Assets and footage

- **Raw footage folder** and clip table (clip, what it is, orientation, HDR?, audio track to use, usable lines with seconds):
- **Product captures** (file, date or commit, what claim it supports):
- **Capture scripts:**
- **Music and SFX:** composed in code (`tools/synth_kit.py`, `tools/sfx_kit.py`) unless the founder supplies licensed tracks:

## 7 · Working rules for this product

- **Autonomy** (from the kickoff): full auto / script gate / every step:
- **Cast file:** `video-brain/CAST.md` (see `CAST.md`). **Style lock:** `video-brain/STYLE-LOCK.md` (written after the first approved video of each format).

- **Who approves before voice or render:**
- **Post or deliver?** Default: deliver files privately; the founders post.
- **Commit policy:**
- **Credit or budget limits** (TTS credits):
- **Where decisions are logged:**


---

<!-- file: shared/CAST.md -->
# Characters and mascots (the cast)

Use this whenever a video has a recurring character: a skit duo, a mascot, a 3D character or a narrator with a face.

**Each product has its own cast.** A business with several products keeps one cast file per product and never mixes them. The `product-focus-cast` skill adds, edits and retires characters. Every format skill reads the cast before it scripts.

## Where the cast lives

- **The cast file:** `video-brain/CAST.md` in the product's repo, next to `BRAND-BRAIN.md`.
- **Art:** `video-brain/cast/<character-id>/`.
- **Several products in one repo:** `video-brain/<product>/CAST.md`.
- **Always confirm the product first.** Ask "Which product is this video for?" before loading a cast. Never assume the product from the character's name.

## One entry per character

```
### <Display name>  (id: <lowercase-id>, product: <product>, status: active | retired | draft)
- Kind: human cartoon | animal | object/mascot | 3D character | abstract shape | real person (consented)
- Role in the story: sceptic | believer | guide | narrator | comic relief | customer-type stand-in (never a fake real customer)
- One-line personality, plus 3 traits, and what they would never do or say
- Look: approved art files (paths), the poses/expressions available, the colours they own, scale on a 1080×1920 frame
- Voice: provider + voice_id + model, pitch/speed/style settings, language(s), accent, a 1-line sample read, or "silent" (speaks only through captions, sounds or gestures)
- Catchphrase(s) (optional, used sparingly) and words they never use
- Relationship to the other characters (who teases whom, who explains)
- Allowed formats: reel / product / investor (bridge only) / LinkedIn / none
- On-screen rules: where they stand, how they enter and leave, shrinking to a corner avatar when the real product is on screen
- Consent and rights: who owns the art, licence, consent if a real person, date approved
- Series they belong to, and first episode
```

## Rules for every character

1. **Characters are clearly characters.** A character is never presented as a real customer, a real review or a real result. When a character speaks a customer's words, the words come from real feedback that the founder confirmed. Otherwise they're the character's own lines.
2. **Approved art only.** Use the files listed in the cast entry.
   - Never redraw, restyle or "improve" a character.
   - Create a new character (in code or with an image generator) only when the founder chose "create one" (see "Three ways to get a character"), and use it only after they approve it and it's in the cast.
   - A missing pose or expression is a question, not a drawing.
3. **One voice per character, locked.** Generate every line with the same voice_id, model and settings, and audition before the first episode. A character's voice never changes mid-series unless the founder says so; then re-voice that series and log it.
4. **One character speaks at a time.** Each line has a speaker id. Mouths or emphasis follow only that character.
5. **The real product stays the hero.** During product shots the characters step aside (corner avatars or off screen). They may point at, tap or react to the real screen; they never cover it.
6. **No borrowed characters.** Never use or resemble another company's mascot, a film or cartoon franchise, a celebrity or a real public figure.
7. **Consistency beats novelty.** Size, position, colours, voice, catchphrases and the stage stay the same across episodes. Only the situation and the hook change.
8. **Products never mix.** A character from one product never appears in another product's video, unless the founder explicitly makes a crossover and both casts record it.

## Three ways to get a character

Ask this in the kickoff (`WORKFLOW.md` §1A, question 5), and again whenever someone asks for a character video and the cast is empty.

| The founder says | What you do |
|---|---|
| **"We have characters"** | Ask for the files, or a link or description. Check them (see "Check the art" in `product-focus-cast`). Write one cast entry each with `status: draft`, audition the voices, run the screen test, then set `active`. Never redraw them |
| **"No characters"** | Don't add any. Use the product, a narrator, the founders or text. Don't ask again unless they bring it up, or a format needs one (then offer once) |
| **"Create one for us"** | Ask the four quick questions: kind, job next to the product, personality in three words, audience. Then design an **original** character **in code**: a layered SVG rig with body, head, eyes that blink, brows, and 6–9 mouth shapes for lip-sync, drawn from simple shapes in the product's colours. Show a sheet of **three different directions** (shape, proportion, colour) on the product's light and dark backgrounds. The founder picks one; refine it into front, three-quarter and one action pose. Then run the voice audition and the screen test |
| **"Not sure"** | Suggest three ideas that fit the product and audience (for example: a sceptical owner and a believing helper; a small mascot built from the logo's shapes; no character, with the founder on camera), each in one line with why. Let them pick, or choose "none" |
| **"Make me into a cartoon" (own photo)** | Follow `product-focus-avatar`: consent first, Claude writes the 8-pose sheet prompt, the founder makes the sheet in any free image AI (or a connected API), `tools/avatar_cut.py` cuts it, then one talking strip per pose (closed / open / oh, from the image AI) goes through `tools/talk_pose.py` so every pose talks with its own drawn mouths. The approved avatar gets a cast entry like any character |
| **"Use an image generator"** | Only if a tool is connected and the founder asks for it. First lock one reference sheet (front, side, back, 4 expressions), then generate every pose from that sheet. Check consistency yourself (face, colours, proportions) before showing anything, and reject drifting images. The approved sheet becomes the cast's art |

**When Claude creates a character:** it's original, never a lookalike of a known mascot or franchise. The design is a proposal until the founder approves it. The approved files are saved in `video-brain/cast/<id>/` (the SVG rig, a PNG of each pose, and the sheet), and are never redrawn after that.

## Adding a new character

When the founder says "add a character", ask these together, in one message, with suggested answers:

1. Which product is it for, and which series or formats?
2. What's their name, what kind of character are they, and what's their role next to the existing cast (sceptic, believer, guide, narrator…)?
3. What's their personality in three words, and what would they never say?
4. **Art:** do you have approved art (files, poses, expressions, a 3D model or turnaround), or should I list the exact poses we need for you to commission?
5. **Voice:** pick from 2–3 auditioned voices, a shifted version of an existing cast voice, or silent?
6. **Language and accent?**
7. Should they replace someone, join the existing duo, or start their own series?
8. **Rights:** who owns the art, and if it's based on a real person, do we have their consent?

**Then:**

1. Write the entry with `status: draft`.
2. Run a 10–15 s **screen test**: the new character with the existing cast, one line each, at the final size, with the real product run.
3. Show it to the founder. Only an approved screen test changes the status to `active`.
4. Log it in the brain's decision log.

## Edge cases (decide these, never improvise them)

| Situation | What to do |
|---|---|
| **One character only** (a solo mascot) | Use a narrator-and-mascot structure, or the mascot talking to the camera. The open loops come from on-screen questions instead of a second character |
| **Three or more characters** | At most two speak in any one beat. Each speaker gets a different screen side and a name tag in the first episode. Give the new one a clear job, or the scene gets crowded |
| **A silent or non-speaking mascot** (a 3D logo, an object, an animal) | It communicates through expressions, gestures, sound cues and captions. A narrator or a second character does the talking. Never invent a voice for it |
| **A 3D or animated mascot** | Use only renders or animation clips the founder supplies or approves (turntables, poses, loops). Light and place it to match the product's look; check the edges on both light and dark stages |
| **Characters in several languages** | The same voice_id with a multilingual model, or a second voice approved per language. The subtitle language follows the platform's audience. Re-audition the name's pronunciation in each language |
| **A character added in the middle of a series** | Introduce them on screen, with a name tag and one line of "who I am" in their first episode. The existing cast reacts. Never assume viewers know them |
| **Retiring or replacing a character** | Set `status: retired` with the date and reason. Never delete the entry. Don't show them again unless the founder says so, and never re-voice old episodes |
| **The founder asks for a crossover** (a character from another product) | Confirm it's on purpose. Both products' casts record the crossover. Each product's brand and real product stay separate in the frame |
| **Art is missing a pose, angle or expression** | Ask. Offer the closest existing pose or a camera framing that avoids it. Never draw or AI-generate it silently |
| **Kids or a vulnerable audience** | No scary, mocking or unsafe actions. No pressure-to-buy lines. Characters don't ask viewers for personal data |
| **A real person as a character** (a founder playing a role) | Label it as a skit. Get consent on file. Never present it as an unscripted customer moment |
| **The voice provider or voice is unavailable** | Stop and tell the founder. Offer the closest audition. Never swap voices silently |
| **The character's catchphrase gets repetitive** | Use it at most once per episode, and not in every episode |
| **Sensitive topics** (health, money, religion, politics) | Characters don't joke about them, and they make no claims about them beyond what the product does |
| **The founder has only a logo** | Offer a mascot built from the logo's shapes and colours (proposal sheet first), or no character |
| **The founder has one flat image** (no layers, one pose) | Animate it as a cut-out: gentle bob, squash on emphasis, a blink and mouth overlay drawn to match. Ask for layered art or more poses for a longer series. Never redraw the face |
| **The founder sends a sketch or photo of a costume or toy** | Treat it as the brief. Propose a clean code-drawn version that keeps its features, and use it only after approval |
| **The founder wants a famous or another brand's character** | Say no, explain rule 6, and offer an original character with the same energy |
| **The founder wants a cartoon of themselves or a real person** | Only with that person's consent, recorded in the cast entry. Label skits as skits. Use their own voice only if they record it or consent to a clone |
| **The founder wants a cloned voice** (their own) | Only their own voice, with their consent and a voice slot on their account. Otherwise pick from library voices |
| **The founder changes their mind about a character mid-series** | Retire it (never delete it), introduce the replacement on screen, and update `STYLE-LOCK.md` |
| **The voice doesn't support the character's language** | Audition a multilingual model or a second voice for that language. Never ship a mispronounced line; check it with a transcript |
| **A character conflicts with the product's brand look** | The brand wins. Place the character on the product's colours; don't recolour the product to suit the character |

## How each format uses the cast

| Format | Characters |
|---|---|
| Instagram reel or Short | The main use: a skit series with the cast. In product runs, they become corner avatars |
| Product video | Optional host or guide: an intro line, reactions, an outro. The real product fills the screen |
| Investor video | Only as a short bridge between chapters or in a product clip. The founders present, and characters never state numbers |
| LinkedIn / X | Usually none. Founders are the voice. A character may appear in a clip that's reused from a reel |
| Founder edit | None, unless the edit inserts a reel clip |


---

<!-- file: shared/MOTION-EFFECTS.md -->
# Motion effects for animated explainer reels (any product)

A toolbox of 18 effects that work in the HTML → frames pipeline. **Pick the ones that explain a line; never stack them all.** Each effect should mark a change in meaning (a new idea, an objection, a proof, a step). Use the brand's colours and type, and transform/opacity for movement.

| # | Effect | What it is | Good for |
|---|---|---|---|
| 1 | **Kinetic words** | Headline words pop in one by one on the voice (scale 0.5 → 1 with a slight overshoot) | Hooks and section titles |
| 2 | **Accent highlight** | One phrase in a contrasting italic serif with a marker bar that wipes in behind it | The word that carries the idea |
| 3 | **Stamp slam** | A big rotated stamp drops from 2.5× to 1× in 0.2 s, with confetti, a ring shockwave and a short camera shake | "free", "approved", "done" |
| 4 | **Halftone wipe** | A diagonal band of dots sweeps across on a cut | Section changes |
| 5 | **Glitch bars** | 3–4 frames of coloured horizontal bars that jitter sideways | Hard cuts, a "wait, what?" |
| 6 | **Snap zoom** | The whole frame zooms ~6% in a few frames and eases back | Accent words, a punchline |
| 7 | **Camera drift** | A slow push-in plus a gentle float of the whole stage | Always on, under everything |
| 8 | **Pose swap + walk** | The presenter changes pose on the beat with a small squash-pop, and slides between positions per section | Every few seconds with a presenter |
| 9 | **Flap cards** | Cards fold down from the top in 3D, one by one | Options, formats, features |
| 10 | **Sticker slap** | A tilted sticker or chip slaps on with an overshoot | Labels, handles, "new" |
| 11 | **Phone or window frame** | A real capture inside a device or window frame | Showing the real product |
| 12 | **Typing terminal** | A command types character by character with a blinking cursor, then results tick in | "One line does it", how it works |
| 13 | **Checklist ticks** | Rows slide in and a green tick pops on each | Answers to an objection |
| 14 | **Counter** | A number counts up to its value | Real numbers only |
| 15 | **Particles** | Soft dots drift upward in the background | Gives life to still moments |
| 16 | **REC corners + step chips** | Viewfinder corners, a "// 03 — first" label and progress dashes for the sections | Orientation in a 30–45 s reel |
| 17 | **Before/after split** | The frame splits with a moving divider | Changes, upgrades |
| 18 | **Orbit** | Small icons circle around the central object | "Works with everything", plenty |

Also useful: an **objection bubble crossed out** (a speech bubble with the doubt, a red strike line that draws across), a **comment box typing the keyword** for the CTA, and a **waveform** that moves only while the voice speaks.

## Sound events

Every visible event gets one short sound: cut → whoosh + a glitch tick; word or chip pop → pop; stamp → thump + impact; typing → soft clicks; tick → ding; number or money → coin. Under it, a 120 bpm bed ducked under the voice (`mix.sh`, MUSIC_DB −20). The sounds are synthesised in `tools/sfx_kit.py`.

## The pace check

- Something changes **at least every 1 s** in an animated explainer (2–3 s is fine for calmer formats). Run `check.sh video.mp4 1`.
- The **first 2 s are never still,** and the hook's text is fully readable on frame 1.
- **Safe zones** for 1080×1920: keep text out of the top 220 px, the bottom 420 px and the right-hand 140 px icon column.
- **Look at stills first:** render 6–12 stills at key moments and check them before a full render.

## One-prompt reel (a template the user can paste)

```
Make a 9:16, [35–45] s animated explainer reel about [product] for [audience], presented by [my avatar / character / no presenter].
HOOK: [the payoff in one line], on screen from frame 1.
STRUCTURE: hook → [2–3 objections, each crossed out and answered with proof] → how it works → CTA "Comment [WORD]" (+ [link] on the last frame).
LOOK: [the brand's background, accent colour, type]; captions above the presenter with the spoken word highlighted.
MOTION: choose from MOTION-EFFECTS.md; something changes every second; first 2 s never still; respect the safe zones.
SOUND: [voice]; a ducked 120 bpm bed; one SFX per on-screen event; −14 LUFS.
PIPELINE: ask me your questions first, show 6 stills before the full render, then render, mix, check and show me v1.
```


---

<!-- file: shared/PIPELINE.md -->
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


---

<!-- file: shared/RULES.md -->
# Video rules for any product (every format, every time)

How every video gets made (ask → build → self-review → founder rounds → style lock) is in `WORKFLOW.md`; characters are in `CAST.md`. These rules are product-agnostic and were learned making a real startup's reels, product films and investor videos. The product's own **brand brain** (`BRAND-BRAIN-TEMPLATE.md`, filled in) supplies the specifics. **If the brain is missing or blank on something a video needs, ask the founder; never guess.**

## 0 · The real-product rule (the strictest one)

**Every product screen in every video is the real product.** This includes cartoons, skits and reels.

- **Allowed:**
  - Captures from the running app (live, its sample workspace, or local dev).
  - The app's own components rendered from its source.
  - Earlier captures checked against the live app.
- **Never:**
  - Invented or "faux" screens presented as the product.
  - Mockup generators or AI-drawn UI.
  - Features that aren't live, shown working.
  - Fake numbers, customers, reviews or testimonials.
- **Framing around a real capture is fine:** a device frame, browser chrome, a cursor, a zoom, a highlight or a callout. Changing what the screen says is not.
- **A screen the story needs that doesn't exist** means you stop and ask.
- **Before every script,** re-check what is live: the brain's "LIVE today" list, recent commits, the live site.

## 1 · Brand

- **Only the brain's colours, fonts and current logo.** Never invent brand colours, and never show a retired logo.
- **Pronounce the product name as the brain says.** Spell it phonetically in TTS text if needed, and check every take.
- **One tagline,** the brain's.
- **A skill's or tool's house style never replaces the brand.**

## 2 · Honesty

1. **Every number has a source;** no source, no number.
2. **Never label a founder or team member as a customer.**
3. **A skit is a skit;** characters are clearly characters.
4. **Drawn or AI faces never stand in for real customers;** use real photos or clearly fictional characters.
5. **Never use footage** that describes the product breaking a platform policy (e.g. review gating).
6. **Name or tag people only with their consent.**
7. **Investor application videos** that ask for "founders talking" (e.g. YC) are never produced or edited.

## 3 · On screen

1. **No "demo", "sample", "practice preview", "example" or "illustration" wording** anywhere: UI badges, overlays, subtitles, voice or CTA. Crop badges out; never paint over UI.
2. **Investor videos never say "pitch", "pitch deck" or "pre-seed pitch".**
3. **Avatars.**
   - The brand's characters or mascots may host reels, product videos and investor videos, clearly as characters. In product moments they shrink to corner avatars; in investor videos the founders stay the presenters.
   - **Customer avatars are real, licensed photos.** Never initials circles ("PR", "SM"); never AI or drawn faces as customers.
4. **Nothing overlaps or crops badly.** The tap lands exactly on the button it presses.
5. **One focal component per shot,** shown whole with margins.
6. **Every chapter gets a spoken intro,** ideally a question.
7. **Real platform icons** when talking about platforms.
8. **The CTA is a clickable-looking button** in the brand's CTA colour, clicked by a cursor.
9. **Text, faces and buttons stay inside the platform safe zone.** For 9:16: x 60–1020, y 285–1635. Text hook in the top third, eyes near the middle, captions lower-middle, nothing under the right-hand buttons.

## 4 · Attention (the dopamine loop)

1. **Frame 0 is complete:** motion, the hook line on screen, and the voice saying the same idea at 0.0 s. Picture, title and voice must each carry the idea alone (the mute test and the eyes-closed test). No logo intro on social.
1a. **The lean inside 3 s:** proof, a pain, a benefit or a surprise. For anything over 25 s, a lock-in promise of what's coming by ~8 s.
2. **Something new every 2–3 s** (a cut, an element landing, a pill changing, a camera move). Check with `tools/distractatron.py`. **Every cut adds information;** no logo stings or unrelated B-roll.
3. **Open loops:** pose a question on screen and answer it a few seconds later; open the next straight away.
4. **A visible progress device:** numbered chapter tags, a counter, a timer.
5. **Re-hook every 5–8 s.**
6. **Answer every question you opened** before the CTA.
7. **One CTA,** aligned with what the video just gave, and someone ready to deliver it.
8. **One or two techniques per video,** chosen on purpose from `SHORT-FORM-CRAFT.md`, with a note of how each changes the edit. Never stack every trick.

The full craft (hook shapes, story structures, retention diagnosis, series design) is in `SHORT-FORM-CRAFT.md`.

## 5 · Sound

- **Music and SFX composed in code** (`tools/synth_kit.py`, `tools/sfx_kit.py`) unless the founder supplies licensed tracks. Never rip music from a reference.
- **The voice leads.** Music is ducked under it (−20 dB for talky reels).
- **SFX have meanings** (see `SOUND.md`). Use them consistently; no constant whoosh.
- **Levels:** each voice line at −16 LUFS; the final file at **−14 LUFS**, true peak ≤ −1.5 dBTP.

## 6 · Working rules

- **Never post.** Deliver the files privately; the founders post.
- **Don't commit** unless asked.
- **Ask before any download** (file, source, size), and **before spending TTS credits** beyond re-takes.
- **Keep private data private;** never send personal details to outside services.
- **Reference videos from other creators** are studied for principles only. Downloads stay private and are deleted after analysis; never reuse their footage, audio, scripts or look, and never put their frames in a deliverable or a public repo.
- **No AI-sounding words** in scripts, captions or on screen (seamless, delve, game-changing, unlock, elevate, leverage…; see `SHORT-FORM-CRAFT.md` §7).
- **Verify before claiming:** frame sheet, attention check, loudness, a transcript of the final mix, a banned-word grep, a real-product audit.
- **Log every decision and every delivered video** in the product's brain.


---

<!-- file: shared/SHORT-FORM-CRAFT.md -->
# Short-form craft: hooks, story, retention, series (any product)

Distilled on 11 Dec 2026 from a frame-by-frame and line-by-line study of 26 top-performing Instagram reels about making reels (transcripts, scene cuts, loudness, speech share and sound accents measured). Only the principles are written here, in our own words. It covers **teaching reels, talking-head reels, faceless explainers, story reels, branded stories and product reels**. Character skits follow the same rules.

These are craft rules, not brand rules. `RULES.md` and the product's brand brain always win (the real product only, no demo wording, no invented numbers). **Borrow principles, never another creator's footage, audio, script, layout or look.**

## 1 · The hook (0–3 s)

### 1.1 Align three channels on one idea

At frame 0 the **picture, the on-screen title and the first spoken words all say the same thing**. Delaying context is the most common cause of an early drop. Check by muting the video (does the picture + title alone say it?) and by closing your eyes (does the voice alone say it?).

### 1.2 The three-part hook

1. **Context:** what this is about, said plainly in the first sentence.
2. **The lean:** a reason to care right now. Pick one: proof (a real number, a real result), a pain the viewer has, a benefit they want, or something surprising.
3. **The snapback:** a turn against what they expect ("…but that's not the problem"). Optional, and it must be true.

### 1.3 Hook shapes that keep working (fill the slot, keep it true)

| Shape | Pattern |
|---|---|
| Expertise | "[N years] of [topic] in [N] seconds" |
| Warning | "Never [do X] until you've [done Y]" / "Don't [X] until you've done this one thing" |
| List | "[N] [things] that [result]" (and deliver every one) |
| Ranking | "Rating [X] from worst to best" |
| Desire | "This is exactly what you want to see when [moment]" |
| Promise | "By the end of this you'll [result]" |
| Self-demonstrating | "This is why [audience] [problem]" said over the problem happening |
| Countdown | "[N] [things] in the next [N] seconds" with a visible timer |
| Series | "[Series name], part [N]" (only once the series exists) |

**One power word** turns a flat title into a curiosity gap ("habits that hurt your sleep" → "**hidden** habits…"). Use at most one, and only if it is true: hidden, overlooked, costly, unexpected, actually, finally, mistake, myth, shortcut.

### 1.3b Hook rules that keep paying

- **Payoff in frame one:** the result the video promises is visible before anything else.
- **First person, present tense:** "I make a video with one line", not "Learn how to…".
- **Text on screen from frame 1,** fully readable without sound.
- **Fix the hook, not the body:** if more than 60% skip in the first 2 s, change only the first 2 s and test again.
- **Never repost the same body** unchanged; change the hook, the first frame or the angle.

### 1.4 Visual hooks (motion at frame 0)

The first frame must already be moving. Options seen working: walking toward the camera, sliding into frame, a fast zoom out or pull back, turning a laptop or phone to camera, a top-down or side angle, tearing or flipping paper away from the lens, an object held as a microphone, a physical timer, a split screen, doing an unrelated action while talking, talking from a moving car or a plane seat. **Pick one; it must fit the idea.**

### 1.5 Proof inside the hook

The strongest hooks show the receipt in the first 3 seconds: the real screen, the real result, the real customer moment. For a product, that's the real product doing the thing. Never a number without a source.

## 2 · The body: structures that hold attention

Attention is borrowed again every few seconds. Every sentence must cause the next ("but", "so", "which means"); "and then" sentences are where people leave.

| Structure | Beats | Best for |
|---|---|---|
| **Story arc** | Hook → Context → Tension → Pivot → Payoff | Founder stories, customer stories, product origin |
| **Script format** | Hook → **lock-in zone** (2–3 sentences that promise what's coming and why it's worth staying) → Body 1 → Re-hook → Body 2 → Re-hook → (Body 3) → (Closing) → CTA aligned with what you give | Teaching, explainers, product how-tos |
| **Lead + loops** | Hook → Lead (carries them to ~10 s) → Body → **Open loop** ("but that's not the biggest one…") → Body → Open loop → Body → CTA | Lists, tips, comparisons |
| **Dopamine loop** | Stakes (a character to root for, something at risk, urgency) → the Big Question → the Head Fake (they expect A, you go to B) → Re-hook → repeat, loops cascading | Longer stories (60–120 s) |
| **Numbered list** | Promise N → deliver 1…N with a visible counter → recap | Utility and save-bait posts |
| **Branded story** | A person and their life → their burden (one vivid metaphor, one sourced stat) → the product enters late, as the relief → the "after" (what they now have time or freedom for) | Product films that shouldn't feel like ads |
| **Sell the after** | The viewer's better version of themselves → what stands in the way → the product as the bridge | Any product video. People buy the after, not the features |

**Payoff rules:** answer every question you opened, before the CTA. A self-demonstrating payoff ("that's what I just did to you") works once per series, not every episode.

## 3 · Reading the retention graph

| Where the curve drops | What's broken | Fix |
|---|---|---|
| Steep in the first 3 s | The hook | Re-align picture, title and voice; add the lean; move proof earlier |
| Slow decline through the middle | The build-up | Add a re-hook or open loop every 5–8 s; cut "and then" sentences; make each cut add information |
| A cliff near the end | The payoff | Pay off what the hook promised; shorten the gap between the last loop and its answer |

**Hook asks a question, build-up strengthens it, payoff answers it.** Test hooks with the body identical (see §8).

## 4 · Frame and edit

- **Safe zone (9:16):** the text hook sits in the top third (below the platform top bar), the eyes around the middle, captions in the lower-middle. Keep everything off the right-hand button column, the very top and the bottom caption area. Use `RULES.md`'s pixel box.
- **Something new every 2–3 s.** A cut is one way; others are an overlay landing, a diagram growing, a chapter label, a counter, a camera move, a prop entering, a location change. Some of the biggest reels in the study had **zero hard cuts**.
- **Each cut adds information.** No logo stings, no unrelated B-roll.
- **Captions:** one to three words at a time, centred low, the key word highlighted in one accent colour. Large, high-contrast, no shadow soup.
- **Chapter labels** ("#1 Repetition", "01 · …") double as a progress device. A full progress bar is a choice per series, not a default; some briefs ban it.
- **Proof inserts:** a real screen, a real result, a real photo, cut in for 1–2 s while the voice continues.
- **Handmade beats AI-looking.** Paper, notebooks, props, real places and real hands read as lived-in; generic stock and AI imagery read as fake.
- **Light the face.** The same reel with warm key light and a separated background looks far more watchable than flat light (a 4-second side-by-side made this point on its own).
- **Visual variety, consistent style:** new places and angles each episode, the same captions, colours and closing card.

## 5 · Sound

Measured across the 26 (see `SOUND.md` for targets):

- **The first word at 0.0 s** in every talking reel. No music intro.
- **Delivery is fast and conversational:** 200–260 words a minute for teaching, ~130–150 for calm explainers. Write for the ear; read it aloud.
- **Music sits under the voice** (typically 15–25 dB below for teaching, ~10–13 dB for emotional stories). **No music** works when the words carry it.
- **Accents match the format:** one per item for lists and quick tips; a handful per video for stories and authority pieces.
- **Pick music by job, not by trend:** informational → light, steady, unobtrusive; motivational → building; storytelling → warm, piano or soft strings; emotional → sparse; challenge or fast tips → upbeat. Compose it or license it; never rip it.
- **Let silence work** before a reveal and after a payoff.

## 6 · Series (why people follow)

A one-off reel gets a view; a series gets a follow. A series needs:

1. **Repetition and branding:** a name and a number ("Day 4 of 30", "Part 6").
2. **The appointment effect:** say when the next one is coming.
3. **Browsability:** covers that look alike, so the profile grid reads as a set.
4. **Visual variety:** new places, angles and props each time.
5. **A distinct editing style:** captions, colours, sounds and end card that are yours.
6. **Lived experience:** real stories, real people, the founders' own words. It must not sound like AI.

Change the situation and the hook each episode, not just the caption.

## 7 · Writing voice

- **Ban AI-sounding words** in scripts, captions and on-screen text: seamless, delve, game-changing, unlock, elevate, leverage, revolutionise, robust, "in today's fast-paced world", em-dash chains, "not just X, it's Y" templates.
- Write like a person explaining to a friend over coffee: short sentences, contractions, concrete nouns.
- **Facts tell, stories sell:** show how one person's day changed.
- Specific beats general ("Tuesday's cold brew" beats "great products").

## 8 · CTAs and testing

- **One CTA.** The keyword comment ("Comment [WORD]") drives comments but only if someone really replies with the promised thing. Other single CTAs: follow for the next part, save, send to a friend, a link.
- **Align the CTA with the body:** the thing you offer must be the next step of what they just watched.
- **Test plan:** keep the body identical and swap only the first ~3–5 s. Judge on 3-second hold and completion first, then qualified replies (the right people commenting the keyword, asking for the setup), then clicks. Views alone don't count.

## 9 · Quality gate (run before delivering any short)

1. Muted: do picture + title say the idea at frame 0? Eyes closed: does the voice?
2. Is the lean (proof, pain, benefit or surprise) inside the first 3 s?
3. Is there a lock-in promise in the first ~8 s for anything over 25 s?
4. Does something change every 2–3 s (`tools/distractatron.py`)? Does every cut add information?
5. Is every opened loop answered before the CTA?
6. Is everything inside the safe zone? Are captions readable on a phone?
7. One CTA, aligned with the body, and someone is ready to deliver it?
8. Banned words (brand and AI) grepped? Every number sourced? Every product screen real?
9. −14 LUFS, voice clear over music, first word at 0 s?
10. Which **one or two** techniques from this guide did this video use, and how did each change the edit? Don't stack every trick in one video.


---

<!-- file: shared/SKILL-MAP.md -->
# Which skill to use, for which job (any product)

The list below is the set this pack was built with. **On every machine or project, run `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` first and drop every row whose skill isn't there.**

Use only the skills below. **If a skill isn't in this table, it isn't installed:** don't pretend to use it, and don't invent its rules. Check with `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` when in doubt.

The pipeline in `PIPELINE.md` (HTML page → Playwright frames → ffmpeg) is the default. Skills help you **design and check** what goes on the page. They never replace the product's brand (from the brand brain) or the real-product rule.

## The map

| Need | Skill (location) | How to use it here | Don't |
|---|---|---|---|
| Series, hooks, scripts, cut lists, captions, hook tests, retention diagnosis, the quality gate | `product-focus-strategy` (this pack) | Run it before any format skill; it writes the script sheet the format skill builds from | Skip the founder's OK on the script sheet |
| Strategy, hooks, scripts, captions, posting plan, quality gate for any short video | `short-form-video-engine` | Its `templates/brand-brain.md` and `video-brief.md`, and its references: hooks, scripts, formats, sound, platforms, quality-gate. Run its quality gate on every reel | Let its generic advice override the founder's rules |
| Your own cartoon avatar from a photo, lip-synced presenter, animated explainer reel | `product-focus-avatar` (this pack) + `MOTION-EFFECTS.md` | Consent first; pose sheet → `avatar_cut.py` → a talking strip per pose → `talk_pose.py` → Rhubarb + `mouth_track.py` → `talking-avatar.js` | Make an avatar of someone who hasn't agreed |
| UGC: cartoon avatar, AI creator via a connected API, or you on camera | `product-focus-ugc` (this pack) | Ask the route, write 40 hooks, budget before any paid call | Fake testimonials; printing an API key |
| Motion for one element (entrances, pops, a button press, a card landing) | `animate` | Decide purpose, property, curve, duration. Use the brand brain's motion tokens (a good default: 140/220/420 ms, `cubic-bezier(.2,.7,.2,1)`), transform/opacity only | Animate layout properties |
| Several elements moving together (lists landing one by one, a phone and its caption, the CTA group) | `choreograph` | Stagger, overlap and what stays still | Move everything at once |
| "Framer Motion / Motion" style springs and gestures ("free motion") | `animate` + `choreograph` + `gestures` | These cover the Motion (Framer Motion) library's way of thinking: springs, interruptible motion, drag. **There is no separate "free motion" or "framer motion" skill installed** | Claim a skill by that name |
| Premium polish, Emil Kowalski's craft ("Emil" skills) | `emil-design-eng` (philosophy) and `review-animations` (strict review against Emil's bar) | Review every animated page before rendering | Skip the review on a CTA or a tap |
| Apple-like fluid, physical motion, springs and materials | `apple-design` | Phone and sheet motion, momentum, depth | |
| Find where motion would help a still stretch | `find-animation-opportunities` (read-only) | Run it on the page when `distractatron.py` flags a still gap | |
| Critique existing motion; plans to fix it | `review-animations`, `improve-animations` | After the first render | |
| Jank or dropped frames in the page | `animation-performance` | Composite-only properties | |
| Name an effect | `animation-vocabulary` | | |
| Framing around **real** product captures (phone frame, browser window, cursor walkthrough, bento of real screens) | `stageshow` (`.claude/skills/stageshow`, see its `references/looks.md`) | Use its frames, masks, crops and cursor choreography **around real captures**, mapped to the brand's tokens | **Never use its faux UI as the product.** Every screen inside the frame must be a real capture or the app's own component (real-product rule) |
| Technical anatomy or spec sheet film | `dimensional-drawing` → `dimensional-drawing-motion` | Only for a physical or component anatomy piece | |
| Visual quality of a page or frame | `impeccable` (`critique`, `polish`, `audit`), `ui-review` | Critique the frame sheet like a designer | Let it restyle the brand |
| A different art direction for a marketing piece | `design-taste-frontend`, `oil-ui` | Explore, then map back to the brand's tokens | Import its system wholesale |
| Remotion (React video), when a video is built in Remotion instead of the HTML pipeline | `remotion-best-practices` (router), `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-multimedia`, `remotion-elements`, `remotion-render`, `remotion-studio`, `remotion-docs`, `remotion-interactivity`, `remotion-upgrade`, `remotion-license` | Only when the founder asks for Remotion or a new project starts in it. **Check `remotion-license` before any commercial render** | Mix Remotion and the HTML pipeline in one video |
| Browser automation for captures | `playwright-cli` (`~/.claude/skills/`) and the repo's own capture scripts | Capturing the real app | Sign in with real customer accounts (use a sample workspace or local dev) |
| Data visuals (market size, numbers on screen) | `dataviz` (a built-in skill) | Investor charts, with every number sourced | Invent figures |
| Brand identity | `brand-identity` | Only for deliberate brand work, never as a side effect of a video | |

## Skills the founder named that are NOT installed

| Name the founder used | What it actually is | Status | What to do instead |
|---|---|---|---|
| "UI mockup video" | `ui-mockup-video` from the MIT-licensed repo `github.com/jerelvelarde/demo-skills` | **Not installed** (the 11 Dec audit reviewed it and didn't install it) | `stageshow` for the framing + `animate`/`choreograph` for the action → state change → result sequence, with **real captures inside**. Install it only if the founder asks; that's a download, so ask first |
| "SaaS product video demo" / launch video | `launch-video` from the same `demo-skills` repo | **Not installed** | `product-focus-product-video` (this pack) + `short-form-video-engine` + the Remotion skills |
| "free motion" | Most likely "Framer Motion" (the Motion library) | No skill by that name | `animate`, `choreograph`, `gestures` |
| "Emily Covers Slicky" | Emil Kowalski's skills | Installed as `emil-design-eng`, `review-animations` (and `animate`/`choreograph`/`gestures` follow the same school) | Use them |

## Retired

- **Cardboard** (the `.cardboard` editor, `cb` CLI): retired by the founder on 11 Dec 2026. Never use it for these videos, even where it is still installed.

## Not for video

Native iOS/Swift skills, product-code skills, `awwwards-*` (web references only; never copy a site), `token-mapping`, `migrate-design-system`, `build-design-system`.


---

<!-- file: shared/SOUND.md -->
# Sound (any product)

## Per-format targets

| | Character reel (Instagram, Shorts) | Founder video (LinkedIn, X) | Investor video | Product video |
|---|---|---|---|---|
| Music | A warm groove matched to the setting (e.g. a 92 BPM café Rhodes groove with short bass, rim and soft hats). Low-passed in tense moments; opens fully on the product | Quiet or none when founders talk. Minimal electronic for a lesson, airy for a story | Composed score: sub kick, clap on 2 and 4, soft hats, a pad. Drops out on the twist; the beat drops on the reveal | Minimal groove; silence before the CTA |
| `MUSIC_DB` | −20 | −20 | −12 / −13 | about −16 |
| SFX a minute | 30–60 (every listed item and every loop) | 1–8 | Few: card pops, chapter tick, the end sting | About 8 in 50 s |
| First sound | The first word at 0.0 s, with a low-passed `bass_drop` + soft `ding` | The hook line at 0 s | A short logo sting, then the founders | The hook at 0 s |

**The research behind it** (26 top reels studied, 25 measured):

- The first word lands at 0.0 s in every talking reel.
- Talking reels run at 200–260 words a minute for teaching and ~130–160 for calm explainers and stories. Write for that pace; never pad with pauses.
- Music sits 15–25 dB under the voice for teaching, ~10–13 dB for emotional stories; **no music** works when the words carry it (one of the biggest reels in the set, about 450K likes, had none).
- Accents follow the format: one per item for lists and quick tips (up to ~70 a minute), a handful per video for stories and authority pieces.
- A change every 2–3 s doesn't have to be a cut; 9 of 26 had no hard cuts.
- Platforms play at about −14 LUFS.

**Music by job:** informational → light and steady; challenge or quick tips → upbeat; motivational → building; storytelling → warm (piano, soft strings); emotional or deep → sparse; day-in-the-life → easy groove. Compose it (`tools/synth_kit.py`) or license it.

## The SFX vocabulary (`tools/sfx_kit.py`): one meaning each

| Sound | Means |
|---|---|
| `pop(f)` (rising `f` per item) | An item in a list lands; a loop question opens (`pop(620)`) |
| `ding(n)` | A loop is answered (`88`); something arrives (`91`); the CTA (`96`) |
| `chime_up()` | Five stars, "all of them", the outro sting |
| `click()` | A real, visible tap or click |
| `thump()` / `impact()` | A prop or phone landing; the CTA slamming in |
| `whoosh()` / `swish()` | A real camera move only, at most one every few seconds |
| `riser(d≤1.4)` | The run-up to a scan or reveal |
| `bass_drop()` | Under frame 0 only (low-passed) |

## Choosing a voice (record the choice in the brand brain)

**Start with the starter roster:** `voices.json` lists six voices with a short sample of each in the repo's `voices/` folder: four in Indian English (one female, three male) and two American women. Play them to the founder (or link the samples), let them pick, and copy `voices.json` into `video-brain/` with their choice as `default`. If a listed voice isn't in their account, add it from the ElevenLabs Voice Library or pick the closest one. Then follow the steps below for anything the roster doesn't cover (another language, a character voice).

1. **Shortlist 4–6 voices** with `creative_list_voices`:
   - filter by language (and accent) and use case (advertisement, informative, social_media);
   - include at least one local-accent voice and one for international viewers.
2. **Audition first.** Ask the founder before spending credits. Generate the same two lines with each candidate: one with the product name, one in the second language if there is one.
3. **The founder picks.** Record the voice_id, model and settings (pitch, speed) in the brain. Never pick silently, and never reuse another product's character voice.
4. **One take per line.** Re-take only for a pronunciation error.

Free option: Kokoro (local). A blend of two voices sounds less robotic (e.g. 55% `af_kore` + 45% `af_aoede` for a warm narrator).

### A roster of switchable voices

If the founder wants to keep several voices and switch between them, keep a roster file in the brand brain. It's a `voices.json` with, for each voice: a short name, the voice_id, the model, the accent and what it's best for. Keep one audition take per voice, all reading the same lines, plus a small listening page.

- **Each brief names its voice.** Keep the script lines in the build folder.
- **To switch voices,** regenerate the same lines with the new voice_id, re-mix, and re-check the beat timings.

## Mixing

All of this is built into `tools/mix.sh`:

- each line levelled to −16 LUFS;
- music sidechain-ducked (threshold 0.012, ratio 6, attack 15 ms, release 400 ms);
- SFX at −7 dB;
- the final file at −14 LUFS, true peak −1.5.


---

<!-- file: shared/WORKFLOW.md -->
# How every video gets made: ask, build, improve, lock

Every format skill follows these four stages. The founder answers questions once and approves at the gates they chose. Claude does everything else: research, script, capture, voice, music, render, checks and fixes.

```
1 ASK (kickoff questions)  →  2 BUILD v1  →  3 IMPROVE (self-review loop, then founder rounds)  →  4 LOCK (STYLE-LOCK.md)
```

## 1 · Ask: the kickoff questions

**When:**

- the first video of a product;
- the first video of a new format or series;
- whenever the request leaves a real decision open.

**How:**

- Ask everything in **one message** (or one question form if the tool has one).
- Ask at most 8 questions, each with a **suggested answer** so the founder can just reply "ok".
- Never ask what the repo, the live site, the brand brain, the cast or `STYLE-LOCK.md` already answer.
- Save the answers in the brand brain or the video brief so nobody is asked twice.

### A · Always (first video for a product)

1. **Product, audience and goal.** Which product, who should watch, and what should they do afterwards (follow, comment, book, sign up, reply to the email)?
2. **Where it goes.** The platform(s) and shape (9:16, 16:9, 1:1), the length, and the language(s) of voice and captions.
3. **Look and feel.** Calm and premium, energetic, playful, or serious? Any video they love? (Links are studied for principles only, never copied.)
4. **Voice.** Founders' own voices, a narrator, characters from the cast, or no voice (text and music)? For a narrator, offer the six starter voices in `voices.json` (ameya, aryan, deepak, mayur, bella, sarah; samples in the repo's `voices/` folder), or another voice they name.
5. **Presenter.** Who is on screen: nobody (product, narrator and text), **your own cartoon avatar made from your photo** (`product-focus-avatar`), a character from the cast, **you on camera**, or **an AI creator** (`product-focus-ugc`, costs credits)? For characters, branch on the answer (full flow: `CAST.md` → "Three ways to get a character"):
   - **"Do you already have characters or a mascot?"** If yes: which ones, and where are the files (images, layered art, a 3D model, a link) or a description? Load or create the cast entry.
   - **If not: "Do you want one?"** Options: *no characters* (product, narrator and text only); *yes, Claude creates an original one*; *not sure, suggest some*.
   - **If Claude creates one:** what kind (person, animal, object or mascot, robot, something abstract), its job next to the product (sceptic, believer, guide, narrator), its personality in three words, and who it's for (kids, shop owners, developers…). Then follow `product-focus-cast`.
6. **The real product.** Where to capture it (live URL, a test account, local dev command), and which features must or must not appear?
7. **How much I do alone** (pick one; it applies until changed):
   - **Full auto:** I build, self-review and deliver. You review the finished video.
   - **Script gate (recommended):** you approve the script and the voice before I render; everything else is automatic.
   - **Every step:** you approve the script, voice, first cut and final.
8. **Budget.** The maximum voice or AI credits I may spend on this video without asking again.

### B · Extra questions per format (only the ones not already answered)

| Format | Ask |
|---|---|
| **Instagram reel / Short** | Which reel family (character skit, real moment, founder talking head, faceless explainer, numbered list)? A one-off or a series (name, number, posting day)? The CTA keyword, and who sends the promised thing? |
| **Product video** | Which feature or flow is the story? Which customer type is the hero? One cut or several (16:9 + 9:16, 30 s + 60 s)? Is a URL or QR in the end card? |
| **Investor video** | Cold email cut (75–90 s) or full film (2–4 min)? The stage and the ask, if it's to be shown at all? Which numbers are confirmed, with their sources? Who presents, and is there raw founder footage? |
| **Founder video (LinkedIn / X)** | Which story or lesson? Raw footage to use (path), or record new takes (I'll write a shot list)? Is it in a series ("Day N of …")? Who posts it, and when? |
| **Founder edit** | Where is the raw footage? What's the final piece (reel, LinkedIn episode, insert for another video)? Any lines that must stay in or must go? |
| **Avatar or UGC video** | Whose face (own photo or with consent), where the pose sheet comes from (free image AI, a connected API, or drawn in code), the outfit, the on-screen handle, and for an AI creator the provider and spend limit |
| **Character video** | Which characters from the cast? The situation and setting? Is anything new needed (a pose, a voice line, a prop)? |

## 2 · Build v1

1. **Plan.** Use `product-focus-strategy` to write hooks, the script sheet, the claims list and the techniques chosen (one or two).
2. **Gate (if the founder chose script gate or every step).** Show the script sheet, the hook options and the voice plan, then wait.
3. **Capture** the real product (`PIPELINE.md`) and look at every capture.
4. **Voice.** Generate it yourself (see "Voices without the founder" below). Check the pronunciation of the product and character names with a transcript.
5. **Sound.** Compose music and SFX in code (`tools/synth_kit.py`, `tools/sfx_kit.py`).
6. **Render and mix** with `tools/render-film.mjs` and `tools/mix.sh`.
7. **Version.** Name the file `v1`.

## 3 · Improve: the loop

### 3a · The self-review loop (before the founder sees anything)

Repeat **up to 3 rounds**, until every check passes:

1. Run `tools/check.sh <video> 3`. It checks loudness, still stretches and the frame sheet.
2. **Look at the frame sheet yourself.** Check that nothing overlaps or crops, text is inside the safe zone, taps land on the real button, the logo is right and every product screen is real.
3. **Transcribe the final mix.** Check the names are said right, there are no banned or AI-sounding words, and the timing matches the captions.
4. Run the quality gate in `SHORT-FORM-CRAFT.md` §9 and the rules in `RULES.md`.
5. **Compare against `STYLE-LOCK.md`,** if the series has one. Every locked value must match.
6. Fix everything found and re-render as v1.1, v1.2, and so on.

Then deliver the best version with a short report:

- what was checked;
- what was fixed;
- anything you couldn't fix, and why.

**Never claim a check you didn't run.**

### 3b · Founder rounds

1. **Turn each note into a concrete change and a rule.** For example, "too fast" becomes: hold every product shot at least 2.5 s.
2. Apply the change and run the self-review loop again.
3. **Deliver v2, v3 and so on,** each with a one-line changelog.
4. Write every new rule into the brain's founder-taste or decision log, so the next video starts with it.
5. **Keep going until the founder approves.** If two rounds pull in opposite directions, show both versions side by side and ask which way to go.

## 4 · Lock: make the approved pattern the standard

When the founder approves a video, write or update `video-brain/STYLE-LOCK.md` (template: `references/templates/style-lock.md`). It has one section per format or series, holding the exact values that made it work:

- length and pace;
- layout zones;
- type sizes;
- colours;
- motion timings and easing;
- transitions;
- caption style;
- cast size and position;
- voices with their settings;
- music BPM, style and level;
- the SFX map;
- the end card and CTA;
- the hook pattern.

**From then on:**

- **Every new video in that format loads `STYLE-LOCK.md` first and matches it.** Only the content changes: the situation, hook, product moment and lines.
- **A lock value changes only when the founder asks.** Update the lock, note the date and reason, and apply it to future videos. Never quietly re-edit approved old videos.
- **A new format starts its own lock.** It never copies another format's values blindly; shared brand values (colours, fonts, logo) still come from the brand brain.

## Voices without the founder

Claude generates every voice line itself, using the first of these that's available:

1. **A voice connector** in the tool (for example ElevenLabs).
2. **An API key** in the environment (`ELEVENLABS_API_KEY`, `OPENAI_API_KEY`).
3. **A local free voice** (Kokoro).

**The voice comes from:**

- the cast entry;
- or the brand brain's voice table;
- or the kickoff answer.

**Rules:**

- Estimate the credit cost first and stay inside the budget. Ask only when a job would go over it.
- Never repeat a paid generation just to retry. Re-take only the line that failed.
- With no voice provider at all, say so once. Then offer the local voice or captions-only, and continue with the founder's choice.

## Which skill for which video

In Claude Code, type the slash command, or just describe the video: `product-focus-videos` routes it. Codex and other tools choose the skill from the request.

| You want | Command | What it does |
|---|---|---|
| Not sure, or several videos | `/product-focus-videos` | Asks the kickoff questions, then routes to the right skill |
| Ideas, hooks, a script, a series plan, or why a video lost viewers | `/product-focus-strategy` | Plans and writes. It renders nothing |
| Instagram reel, Short or TikTok | `/product-focus-reel` | Skit, real moment, founder talking head, faceless explainer or list |
| Product, feature, explainer or launch video | `/product-focus-product-video` | The real product, told as a story, 16:9 + 9:16 |
| Investor video | `/product-focus-pitch` | Founders open it, hooked in 30 s, "Let's talk" |
| Founder video for LinkedIn or X | `/product-focus-linkedin-x` | The founders' own voices, a "Day N" series, plus the post text |
| Edit raw founder footage | `/product-focus-founder-edit` | Transcripts, cuts on word boundaries, levelled voice, captions |
| Add, change or retire a character or mascot | `/product-focus-cast` | Interview, art check, voice audition, screen test |

## Edge cases for the whole workflow

| Situation | What to do |
|---|---|
| **No brand brain yet** | Build it first from the repo and live site, and ask only the blanks |
| **The product can't be captured** (no URL, needs a login, app not running) | Ask once for a test account or the dev command. Never draw the UI instead |
| **A feature in the script isn't live** | Cut it, or show it as clearly labelled roadmap, never as working (investor video only) |
| **The founder wants something that breaks a rule** (fake numbers, "demo" labels, unreleased features as live) | Say which rule and why, and offer the closest honest version |
| **The founder gives a reference video** | Analyse it for structure, pacing and sound only (START-PROMPT part C). Keep the analysis in the brain. Never copy its footage, music or look, never publish its frames, and delete downloads afterwards |
| **There are several products** | Ask which product. Load only that product's brain, cast and lock |
| **Two requests at once** (reel + product video) | Do them one at a time. Share the captures, keep separate locks |
| **The budget runs out mid-video** | Stop before going over it. Say what's left and the cost to finish |
| **A tool is missing** (ffmpeg, Playwright, Python packages) | Say exactly what's missing and the install command. Install only after the founder says yes |
| **The founder goes quiet at a gate** | Wait. Never post, publish or spend past the gate |
| **An approved series needs a fresh look** | Only on the founder's request. Start a new lock version (v2) and leave the old one in history |


---

<!-- file: templates/episode-brief.md -->
# Character-reel episode brief (fill in; founder's OK before recording voice)

- **Series / episode slug:**
- **The one idea (one sentence):**
- **Source** (content plan / pillar):
- **True in the product today?** (brand brain "LIVE today" line, or the screen you'll capture):
- **Length target** (27–42 s):

## Lines (customer's language; speaker)
| id | speaker | line | on screen |
|---|---|---|---|
| b1 | believer | (the hook, spoken at 0.0 s) | headline + first loop pill |
| s1 | sceptic | | |
| … | | | |
| b_last | believer | "… Comment [WORD]." | CTA button |

## Dopamine loops (question → answer, ≤ 5 words each)
1. ? → ✓   2. ? → ✓   3. ? → ✓   4. ? → ✓

## Chapter tags
01 · … / 02 · … / 03 · … / 04 · …

## Real product shots
| Moment | Screen | Source (capture script / file) |
|---|---|---|

## SFX moments (SOUND.md vocabulary)

## Voice credit estimate (lines × takes):


---

<!-- file: templates/script-sheet.md -->
# Script sheet (one per episode; founder's OK before voice or credits)

- **Series · episode:**
- **The one idea (one sentence, true in the product today):**
- **Audience and the moment they watch:**
- **Structure** (story arc / script format / lead + loops / dopamine loop / numbered list / branded story / sell the after):
- **Length target:**
- **Lessons used (1–2 from `SHORT-FORM-CRAFT.md`) and how each changes this video:**
  1.
  2.

## Hooks (body identical after the hook)

| | Frame-0 picture | On-screen title | First spoken words | Lean (proof / pain / benefit / surprise) |
|---|---|---|---|---|
| A | | | | |
| B | | | | |

Muted test: picture + title say it? Eyes-closed test: voice says it?

## Timecoded script and cut list

| Time | Voice line | On-screen title / caption | Picture (real source: file, capture, timecode) | Sound (cue → meaning) | New information this cut adds |
|---|---|---|---|---|---|
| 0.0– | | | | | |
| | | | | | |

Loops: opened at __ s → answered at __ s (every one answered before the CTA).

## CTA (one)

- Words:
- Who delivers it (who replies to the keyword, where the link goes):

## Caption

```
[hook restated]
[the pain, in the customer's words]
[the after]
[the one CTA]
[3–5 hashtags]
```

## Claims and how each was verified

| Claim | Verified by (seen in live product / source of number) |
|---|---|

## Test plan

What changes between A and B, the date and slot, and what decides the winner (3-s hold, completion, qualified replies).


---

<!-- file: templates/series-plan.md -->
# Series plan (one per series)

- **Series name and numbering** ("[Name] · 01", "Part N", "Day N of 30"):
- **Platform(s) and cadence** (and the appointment line said at the end, e.g. "Part 3 on Thursday"):
- **Who it's for:**
- **The repeatable shape:** one moment → one action → one payoff:
- **What changes each episode** (situation, hook, location, person):
- **What never changes** (series tag, captions style, colours, sound cues, end card, CTA):
- **Cover rule** (so the profile grid reads as one set):
- **Host** (founders / a character / faceless) and **voice**:
- **The real product moment in every episode:**
- **Claims it must never make:**

## Six-attribute check (`SHORT-FORM-CRAFT.md` §6)

| Attribute | How this series does it |
|---|---|
| Repetition and branding | |
| Appointment effect | |
| Browsability | |
| Visual variety | |
| Distinct editing style | |
| Lived experience | |

## First five episodes

| # | Situation | Hook A | Hook B | Payoff | Real product moment |
|---|---|---|---|---|---|
| 01 | | | | | |
| 02 | | | | | |
| 03 | | | | | |
| 04 | | | | | |
| 05 | | | | | |


---

<!-- file: templates/style-lock.md -->
# STYLE-LOCK: the approved pattern (save as `video-brain/STYLE-LOCK.md`)

Every new video in a locked format matches these values. Only the content changes. A value changes only when the founder asks; give each change a date and a reason.

## <Format or series name>   (lock v1 · approved <date> from <video file + version>)

**Shape**

- Aspect, size, fps:
- Length (target, min–max):
- Pace (words a minute), the longest still stretch allowed:
- Hook pattern (frame-0 picture, title, first words):
- Structure (beats with times):
- Techniques used (1–2) and how:

**Look**

- Canvas or stage (hex):
- Layout zones (top bar, kicker, headline, middle, loop pill, subtitles, footer), with pixel boxes:
- Type (font, size, weight per role):
- Colours per role (headline line 1 and 2, accent, CTA):
- Product framing (device frame, scale, shadow, safe margins):
- Transitions (which ones, at most how many):
- Motion (durations, easing, stagger):
- Captions (words per card, position, highlight colour):

**Cast** (if any)

- Who appears, their size and position, their product-mode corner position:
- Voice per character (provider, voice_id, model, pitch, speed):

**Sound**

- Music (style, BPM, level under the voice, where it drops or opens):
- SFX map (sound → meaning, level):
- Loudness (−14 LUFS integrated, true peak ≤ −1.5):

**End**

- End card, CTA wording, button style, cursor click, QR or URL:

**Changes**

| Date | Value | From → To | Reason (founder's words) |
|---|---|---|---|


---

<!-- file: templates/video-brief.md -->
# Video brief (fill in, get the founder's OK before recording voice or rendering)

- **Format:** Instagram reel / LinkedIn-X / Investor video / Product video / Founder edit
- **Platform(s) and who watches:**
- **Length and size(s):**
- **The one idea (one sentence):**
- **The hook (frame 0, word for word):**
- **The CTA (word for word, on the orange button):**

## True today? (every claim → its source)
| Claim / screen | Source (brand brain LIVE line, capture file, footage clip + seconds) |
|---|---|

## Script / beat sheet
| Time | On screen (real product source) | Voice line | Sound (music state, SFX) |
|---|---|---|---|

## Voice
- Who speaks (founders’ real takes / character voice / narrator / product voice: chosen? ______)
- Credit estimate if ElevenLabs:

## Skills to use (from SKILL-MAP.md only)

## Deliverables
- [ ] master .mp4  - [ ] -mobile.mp4  - [ ] .srt  - [ ] cover .png  - [ ] post text / caption  - [ ] notes .md

## Open questions for the founder
