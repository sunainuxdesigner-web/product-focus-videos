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

## 1 · The first prompt (use this once per product)

```
/product-focus-videos

Get ready to make videos for the product in this folder.
1. Read the product-focus-videos skill and everything in its references (rules, workflow, cast, craft, pipeline, sound, skill map, templates).
2. Build the brand brain (video-brain/BRAND-BRAIN.md) from this repo and the live site [YOUR URL]: name and pronunciation, colours, fonts, logo, who it's for, what's LIVE today and what isn't. Never guess.
3. Check for video-brain/CAST.md (characters/mascots) and video-brain/STYLE-LOCK.md (approved patterns) and load them if they exist.
4. Find where the real product can be captured and test one screenshot.
5. Check the video tools and the voice options you can use (connector, API key or a free local voice).
6. Ask me the kickoff questions you can't answer yourself — in one message, with a suggested answer for each — including how much you should do on your own and my credit budget.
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

---

## 3 · Characters and mascots

Characters are saved per product in `video-brain/CAST.md`. Every video uses the cast of the product it's for, and casts never mix between products.

### Add a character (the first one, or another one later)

```
/product-focus-cast
Add a character for [product]: [name], a [kind: cartoon person / animal / 3D mascot / object] who is the [sceptic / believer / guide / narrator]. Art is in [folder] (or tell me the poses to commission). Audition 2–3 voices for them within [credit budget], then make a 10–15 s screen test with the rest of the cast and the real product.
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

**Always true:**

- only your real product on screen;
- no "demo / example" labels;
- nothing is posted or committed unless you ask;
- credits are spent only within your budget.


---

---
name: product-focus-videos
description: One combined video skill for any product. It asks a few kickoff questions, then makes the video itself and routes to the right format: strategy (hooks, scripts, series), Instagram reels (character skit, real moment, talking head, faceless, list), LinkedIn and X founder videos, investor videos sent by email, real-product videos, founder footage edits, and the character/mascot cast. It carries the shared rules (only the real product, no demo wording, a hook at frame 0, the dopamine loop, composed sound at −14 LUFS), the workflow (ask → build → self-review → founder rounds → style lock so approved videos set the pattern), the code pipeline with portable tools and the map of installed skills. Use for any video, reel, short, film or edit request for any product, or to get started with a new product.
---

# Video studio (any product, all formats)

## Get ready (first message in a new chat)

1. **Find or create the product's brand brain.** Look for `BRAND-BRAIN.md` (or a `video-brain/` folder) in the product repo. If none exists, copy `references/shared/BRAND-BRAIN-TEMPLATE.md`, fill in what the repo, the live site and the founder's files show, and **list every blank as a question for the founder**. Never guess a colour, a number, a role or a live feature.
2. **Read** `references/shared/RULES.md`, `WORKFLOW.md` (how every video is made), `CAST.md` (characters), `SHORT-FORM-CRAFT.md`, `PIPELINE.md`, `SOUND.md` and `SKILL-MAP.md`. Load the product's `video-brain/CAST.md` and `video-brain/STYLE-LOCK.md` if they exist.
3. **Check the tools:** ffmpeg, Node + Playwright + Chrome, a Python venv (numpy, scipy, soundfile, Whisper), and TTS access. Ask before installing anything.
4. **Ask the kickoff questions** (`WORKFLOW.md` §1A, plus §1B for the format once it's known) that the brain doesn't answer yet. Ask them in one message, with a suggested answer for each.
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

**Templates** (`references/templates/`): `script-sheet.md`, `series-plan.md`, `episode-brief.md`, `video-brief.md`, `style-lock.md`. **Tools** (`references/shared/tools/`): `render-film.mjs`, `mix.sh`, `check.sh`, `synth_kit.py`, `sfx_kit.py`, `distractatron.py`.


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

## Add a character

1. **Interview the founder** with the eight questions in `CAST.md` → "Adding a new character". Ask them in **one message**, with a suggested answer for each. Use the tool's question UI if there is one.
2. **Check the art.**
   - List the files and the poses and expressions available.
   - Check transparent edges on a light and a dark stage.
   - List missing poses as a request. **Never draw or AI-generate the character** unless the founder asks for it and approves the result.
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

<!-- file: shared/BRAND-BRAIN-TEMPLATE.md -->


---

<!-- file: shared/CAST.md -->


---

<!-- file: shared/PIPELINE.md -->


---

<!-- file: shared/RULES.md -->


---

<!-- file: shared/SHORT-FORM-CRAFT.md -->


---

<!-- file: shared/SKILL-MAP.md -->


---

<!-- file: shared/SOUND.md -->


---

<!-- file: shared/WORKFLOW.md -->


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
