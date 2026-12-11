# Product Focus Videos

**Make videos about your product just by asking.** Claude does the work for you: it writes, records, edits and checks the video. You answer a few questions and say "yes" or "change this".

[![The 76-second launch video, made with these skills: what Product Focus Videos is and how to use it in three steps](media/video/preview.gif)](media/video/product-focus-videos-launch.mp4)

▶️ **[Watch the launch video with sound (MP4, 76 s, 16:9)](media/video/product-focus-videos-launch.mp4)** · [smaller copy for phones](media/video/product-focus-videos-launch-mobile.mp4) · [captions](media/video/launch-video.srt). Claude made all of it with the tools in this repo: the frames, the composed music, the sound effects, the lip-sync and the voice (Bismil, generated with [ElevenLabs](https://elevenlabs.io)). Every screen in it is real: the live GitHub page, the real installer and the README. How it was made, and the source of every screen: [`media/video/NOTES.md`](media/video/NOTES.md).

[![The 47-second intro reel: a talking cartoon avatar, made from photos, explains the skills](media/intro-reel/preview.gif)](media/intro-reel/intro-reel.mp4)

▶️ **[Watch the intro reel (MP4, 47 s, 9:16)](media/intro-reel/intro-reel.mp4).** A talking cartoon made from photos with `product-focus-avatar` (art from ChatGPT, everything else in code). The avatar is the author's own face: [not licensed for reuse](#15--questions-and-problems). Every one of its 8 poses has its own drawn mouths (closed, open, round), swapped in place on every syllable, with blinks and a pose change on each beat, 16 motion effects, one sound per on-screen event, and nothing still for more than a second. The voice is Bismil, generated with [ElevenLabs](https://elevenlabs.io). Captions: [intro-reel.srt](media/intro-reel/intro-reel.srt). Source: [`media/intro-reel/source/`](media/intro-reel/source/).

---

## Quick start (2 minutes)

**1 · Install it, with one command.** Open a terminal inside your product's folder (the code of the app the videos are about) and paste:

```bash
curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash
```

**…or let Claude install it.** Open Claude Code in your product's folder and paste this as your first message:

```
Install the Product Focus Videos skills from https://github.com/sunainuxdesigner-web/product-focus-videos
Run its one-line installer: curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash -s -- --yes --start none
Then tell me what it installed and which video tools are missing (and how to get them).
After that, use the product-focus-videos skill: read it, look at the product in this folder, and ask me your first questions before making anything.
```

If the `/product-focus-…` commands don't show up straight away, restart Claude Code (`/exit`, then `claude`) so it loads the new skills. **Codex:** paste the same message. **A chat-only AI** (claude.ai, ChatGPT, Gemini): upload [`PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`](PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md) and paste the first prompt from [START-PROMPT.md](START-PROMPT.md).

**2 · Ask for a video.** For example:

```
/product-focus-videos
Make a 30-second Instagram reel about [product] for [who it's for]. Ask me your questions first.
```

It asks a few questions, shows you the script, makes the video, checks it, and saves the style you approve. More prompts: [section 5](#5--start-the-first-prompt) and [section 7](#7--prompts-for-every-kind-of-video). **Want your own talking cartoon?** [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).

---

## Contents

1. [What is this? (the simple version)](#1--what-is-this-the-simple-version)
2. [What you can make](#2--what-you-can-make)
3. [Install it (one command)](#3--install-it-one-command)
4. [What gets installed](#4--what-gets-installed)
5. [Start: the first prompt](#5--start-the-first-prompt)
6. [How a video gets made, step by step](#6--how-a-video-gets-made-step-by-step)
7. [Prompts for every kind of video](#7--prompts-for-every-kind-of-video)
8. [Characters and mascots](#8--characters-and-mascots)
9. [Voices (listen here)](#9--voices-listen-here)
10. [Slash commands: which one for which video](#10--slash-commands-which-one-for-which-video)
11. [Which AI tools it works with](#11--which-ai-tools-it-works-with)
12. [What you need on your computer](#12--what-you-need-on-your-computer)
13. [What's in this repo](#13--whats-in-this-repo)
14. [Rules it always follows](#14--rules-it-always-follows)
15. [Questions and problems](#15--questions-and-problems)

---

## 1 · What is this? (the simple version)

- **A "skill" is a set of instructions an AI assistant can learn.** This repo has **10 skills** that teach Claude (or Codex) to make videos.
- **You install them once** with one command.
- **Then you talk to Claude** in your product's folder: "Make an Instagram reel about my app."
- **Claude asks you a few questions,** like "Which voice do you like?" or "Do you want a character?"
- **Claude makes the video by itself:**
  - takes pictures and recordings of your real app;
  - writes the script;
  - makes the voice;
  - makes the music;
  - puts it all together.
- **Claude watches its own video** and fixes mistakes before you see it.
- **You say what to change.** It makes a new version, and repeats until you're happy.
- **When you say "approved",** it remembers that style, and your next videos look and sound the same.

That's it. You don't need to know video editing.

---

## 2 · What you can make

| | Video | What you get |
|---|---|---|
| 📱 | **Instagram reel, YouTube Short, TikTok** | A vertical video of up to about 60 s with a strong first second, captions and a call to action. Six styles: a **character skit**, a **real customer moment**, a **founder talking to camera**, a **faceless explainer**, an **animated explainer with a presenter**, and a **numbered list** |
| 🎬 | **Product video** | An explainer, feature or launch video (20–90 s) in wide 16:9 and vertical 9:16, told as a short story with your real app on screen |
| 📈 | **Investor video** | A 75–90 s video you can send to investors by email: the founders open it, it hooks in 30 s, and it ends with "Let's talk" |
| 💼 | **LinkedIn / X founder video** | A founder-led series ("Day 1 of 10"), with captions and the post text written for you |
| ✂️ | **Founder footage edit** | Your phone recordings turned into a clean edit: cut on words, levelled voice, name cards, captions |
| 🧑‍🎨 | **Your own cartoon avatar** | Upload one photo, get an 8-pose cartoon of you that talks, lip-synced to every word, presenting fast animated reels |
| 🤳 | **UGC videos** | Creator-style videos three ways: your cartoon avatar (free), an AI creator through a connected API (budgeted), or you on camera with a shot list |
| 🎭 | **Characters and mascots** | Your own characters, or brand-new ones Claude designs, kept the same in every video |
| 🧠 | **Plans and scripts** | Series ideas, hooks, timed scripts, captions, and "why did people stop watching?" fixes |

---

## 3 · Install it (one command)

**Open a terminal inside your product's folder** (the code of the app the videos are about), then paste:

```bash
curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash
```

**Or clone it first:**

```bash
git clone https://github.com/sunainuxdesigner-web/product-focus-videos.git && cd product-focus-videos && ./install.sh
```

**What the installer does:**

1. It finds the AI tools on your computer and installs the 10 skills for each one:
   - **Claude Code:** `~/.claude/skills`;
   - **Codex:** `~/.codex/skills`;
   - **other Agent Skills tools:** `~/.agents/skills`.
2. If you already have a skill with the same name, it keeps a backup of it.
3. It checks the video tools (ffmpeg, Node + Playwright, Python). It tells you what's missing and how to install it, but never installs anything by itself.
4. It says **"✅ Everything is done"**, then offers to open Claude Code or Codex right there with the first prompt already typed.

**Installer options:**

| Flag | What it does |
|---|---|
| `--claude` / `--codex` / `--agents` | Install only for that tool |
| `--project [DIR]` | Install into one project (`DIR/.claude/skills` + `DIR/.agents/skills`) instead of your home folder |
| `--start claude\|codex\|none` | Choose what opens after installing |
| `--yes` | Don't ask anything |
| `--uninstall` | Remove the skills |

**Or let Claude do it:** open Claude Code in your product's folder and paste:

```
Install the Product Focus Videos skills from https://github.com/sunainuxdesigner-web/product-focus-videos
Run its one-line installer: curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash -s -- --yes --start none
Then tell me what it installed and which video tools are missing (and how to get them).
After that, use the product-focus-videos skill: read it, look at the product in this folder, and ask me your first questions before making anything.
```

Pass options through curl like this: `curl -fsSL …/install.sh | bash -s -- --codex --start codex`.

**Updating:** run the same command again. **Removing:** add `--uninstall`.

---

## 4 · What gets installed

Ten folders, one per skill. Each has a `SKILL.md` (the instructions) and a `references/` folder (guides, templates and tools).

| Skill | Slash command | What it does |
|---|---|---|
| **product-focus-videos** | `/product-focus-videos` | **Start here.** It reads your product, asks the kickoff questions, and sends each request to the right playbook. It holds all the shared guides, templates and tools |
| **product-focus-strategy** | `/product-focus-strategy` | Plans before building: series ideas, hooks, timed scripts, captions, hook A/B tests, retention fixes |
| **product-focus-reel** | `/product-focus-reel` | Instagram reels, Shorts and TikTok |
| **product-focus-product-video** | `/product-focus-product-video` | Product, explainer, feature and launch videos |
| **product-focus-pitch** | `/product-focus-pitch` | Investor videos sent by email (the word "pitch" is only in the skill name, never on screen) |
| **product-focus-linkedin-x** | `/product-focus-linkedin-x` | LinkedIn and X founder videos, plus the post text |
| **product-focus-founder-edit** | `/product-focus-founder-edit` | Editing founders' raw recordings |
| **product-focus-cast** | `/product-focus-cast` | Characters and mascots: add, create, voice, test, retire |
| **product-focus-avatar** | `/product-focus-avatar` | Your photo → an 8-pose cartoon → a lip-synced presenter in animated explainer reels |
| **product-focus-ugc** | `/product-focus-ugc` | UGC-style videos: your avatar, an AI creator (Higgsfield or another connected API), or you on camera |

**Inside every skill's `references/`:**

| File | What it's for |
|---|---|
| `shared/RULES.md` | The rules every video follows (section 14) |
| `shared/WORKFLOW.md` | How every video is made: ask → build → self-review → your notes → lock |
| `shared/CAST.md` | How characters and mascots work, with every edge case |
| `shared/MOTION-EFFECTS.md` | 18 motion effects, the sound for each event, the 1-second pace check and a one-prompt reel template |
| `shared/SHORT-FORM-CRAFT.md` | The craft of short videos: hooks, structure, retention, editing, sound, series, a 10-point quality gate |
| `shared/PIPELINE.md` | The video pipeline, step by step |
| `shared/SOUND.md` | Voice, music, sound effects and loudness |
| `shared/voices.json` | The six starter voices (section 9) |
| `shared/SKILL-MAP.md` | Other skills that can help, if you have them installed |
| `shared/BRAND-BRAIN-TEMPLATE.md` | The form Claude fills in about your product |
| `shared/tools/` | `render-film.mjs` (draws frames), `mix.sh` (mixes and encodes), `check.sh` (checks the video), `synth_kit.py` (music), `sfx_kit.py` (sound effects), `distractatron.py` (finds boring still moments), `avatar_cut.py` (pose sheet or strip → transparent poses), `pose_canvas.py` (a pose on magenta, to upload), `talk_pose.py` (a talking strip → base pose, mouth patches, eyes, check image), `talk_strip.py` (the patch maker), `mouth_track.py` (Rhubarb + loudness → 30 fps mouth track), `avatar_data.py` (poses + track → `data.js`), `talking-avatar.js` (drop-in talking avatar for a page), `mouth_fit.py` (older fallback) |
| `templates/` | `script-sheet.md`, `series-plan.md`, `episode-brief.md`, `video-brief.md`, `style-lock.md` |

**What Claude creates in your product's folder** (nothing is created outside it):

```
video-brain/
├── BRAND-BRAIN.md     your product: name, colours, fonts, logo, audience, what's live today
├── CAST.md            your characters and mascots (if any)
├── STYLE-LOCK.md      the approved style of each format, written after you approve a video
├── voices.json        your chosen voices
└── cast/<name>/       character art (yours, or the ones Claude designs and you approve)
```

The videos themselves go in a build folder Claude tells you about (for example `videos/<name>/`), with an MP4 for each size, captions (`.srt`) and a cover image.

---

## 5 · Start: the first prompt

Open **Claude Code** in your product's folder and paste this. Change `[YOUR URL]` to your website, or delete that part.

```
/product-focus-videos

Get ready to make videos for the product in this folder.
1. Read the product-focus-videos skill and everything in its references (rules, workflow, cast, craft, pipeline, sound, voices, skill map, templates).
2. Build the brand brain (video-brain/BRAND-BRAIN.md) from this repo and the live site [YOUR URL]: name and pronunciation, colours, fonts, logo, who it's for, what's LIVE today and what isn't. Never guess.
3. Check for video-brain/CAST.md (characters/mascots) and video-brain/STYLE-LOCK.md (approved patterns) and load them if they exist.
4. Find where the real product can be captured and test one screenshot.
5. Check the video tools and the voice options you can use (connector, API key or a free local voice).
6. Ask me the kickoff questions you can't answer yourself — in one message, with a suggested answer for each — including characters, voice, how much you should do on your own, and my credit budget.
Then reply "done" and ask which video to make first.
```

**In Codex or another tool without slash commands,** delete the first line and start with: *"Use the product-focus-videos skill."*

**The kickoff questions it will ask** (only the ones it can't answer from your repo):

| # | Question | Example answer |
|---|---|---|
| 1 | Who's the video for, and what should they do after watching? | "Salon owners; try the free plan" |
| 2 | Where will it be posted, how long, and in what language? | "Instagram, 30 s, English" |
| 3 | What should it look and feel like? | "Our brand colours, calm and premium" |
| 4 | Whose voice? (founders, one of the six voices, a character, or none) | "sarah" |
| 5 | **Who's on screen:** nobody, your cartoon avatar, a character, you on camera, or an AI creator? | "My cartoon avatar from my photo" |
| 6 | Where can it capture the real product? | "The local dev server, logged in as the test user" |
| 7 | **How much should it do on its own?** Full auto, show me the script first, or ask at every step | "Show me the script first" |
| 8 | **Credit budget** for paid voices | "Up to 2,000 ElevenLabs credits a month" |

The format you pick adds a few questions of its own. For a reel, for example: which reel style, a one-off or a series, and the CTA keyword.

---

## 6 · How a video gets made, step by step

These pictures are frames from the video at the top of this page.

| | |
|---|---|
| ![Run one command](media/steps/2-install.jpg) | **1 · Install.** One command installs the 10 skills into Claude Code and Codex. |
| ![Answer a few questions](media/steps/3-questions.jpg) | **2 · Questions.** Claude asks what it can't find out itself, once, in one message, with a suggested answer for each. |
| ![Claude builds it](media/steps/4-build.jpg) | **3 · Build.** It captures your real product, writes a timed script, generates the voice, composes the music and renders every frame in code. |
| ![It checks its own work](media/steps/5-checks.jpg) | **4 · Self-review.** It checks its own video (loudness, no still moments longer than 3 s, the transcript matches the script, no banned words, only the real product), fixes what it finds, and repeats up to 3 times before you see it. |
| ![You approve, it becomes your style](media/steps/6-approve-and-lock.jpg) | **5 · Your notes, then lock.** You say what to change; you get v2, v3… each with a one-line changelog. When you say "approved", the exact style goes into `video-brain/STYLE-LOCK.md`, and every later video in that format matches it. |

**What happens behind the scenes:**

```
your words ──► brand brain + kickoff answers ──► brief / script sheet
                                                    │
   real product captures (Playwright) ◄─────────────┤
   voice (ElevenLabs, or a free local voice) ◄──────┤
   music + sound effects composed in code ◄─────────┤
                                                    ▼
          HTML page with window.render(t) ──► frames (Playwright) ──► ffmpeg mix at −14 LUFS ──► MP4
                                                    │
                    check.sh: loudness · still stretches · frame sheet · transcript · banned words
                                                    │
                          you: notes ──► v2, v3 … ──► "approved" ──► STYLE-LOCK.md
```

**What it never does without asking:** post anything, commit to git, spend more credits than your budget, download files, or show features that aren't live.

---

## 7 · Prompts for every kind of video

Fill in the brackets, or leave them out and Claude will ask. All of these are also in [START-PROMPT.md](START-PROMPT.md).

**📱 Instagram reel / Short / TikTok**

```
/product-focus-reel
Make an Instagram reel for [product] aimed at [who]. Style: [character skit / real customer moment / founder talking head / faceless explainer / numbered list — or suggest one]. Idea: [one line, or "suggest three"]. Language: [ ]. CTA: [Comment WORD / follow / link].
Ask me anything the brain, cast and style lock don't answer, then build it, self-review it, and send me v1.
```

**🎬 Product video**

```
/product-focus-product-video
Make a [30 / 60 / 90] s product video for [product] showing [feature or flow], with [customer type] as the hero. Sizes: [16:9 + 9:16]. Voice: [narrator name / founder / character / none]. End card: [URL or QR].
Only the real product on screen. Ask what's missing, then build, self-review and send me v1.
```

**📈 Investor video**

```
/product-focus-pitch
Make an investor video for [product]: [a 75–90 s cold-email cut / a full 2–4 min film]. Founders: [names and roles], raw takes in [folder] (or write us a shot list). Numbers we can show, with sources: [ ]. Ask: [show it or not].
Founders open it, hook in 30 s, close on "Let's talk". Ask what's missing, then build it.
```

**💼 LinkedIn / X founder video**

```
/product-focus-linkedin-x
Make a founder video for LinkedIn and X about [story or lesson] — [Day N of our series / a one-off]. Footage: [folder], or write us a shot list and we'll record it. Write the post text too.
```

**✂️ Edit raw founder footage**

```
/product-focus-founder-edit
Edit the raw footage in [folder] into [a 60 s founders reel / a LinkedIn episode / an insert for the investor video]. Keep: [lines]. Cut: [anything]. Transcribe everything first and show me the chosen lines before cutting.
```

**🧠 Plan first**

```
/product-focus-strategy
Plan a [reel series / content month / launch] for [product] aimed at [who]. Give me 3 series ideas, 3 hooks each, and a full script sheet for the best episode. Nothing rendered yet.
```

**🔁 Notes, approval and changing the style**

```
v[N] notes: [what's wrong, in your words]. Fix these, self-review again, and send v[N+1] with a one-line changelog.
```

```
Approved. Lock this as the pattern for [format/series] in video-brain/STYLE-LOCK.md and use it for every future [format] video.
```

```
Change the lock: [value] → [new value], because [reason]. Apply it from the next video on.
```

**👀 "Make one like this video I saw"**

```
Analyse this video for structure, pacing and sound only — not its footage, music or look: the hook, the beat sheet with timestamps, cuts a minute, the music level, every sound effect, the voice and the CTA. Tell me the one or two techniques worth using for [product], write the brief, and wait for my OK. Keep the analysis private and delete any download afterwards.
```

---

## 8 · Characters and mascots

Characters are optional. Claude asks about them in the kickoff, and again the first time a video could use one.

**Claude asks:** "Do you already have characters or a mascot? If not, do you want one?"

| Your answer | What happens |
|---|---|
| **"Yes, we have them"** | Share the files (images, layered art, a 3D model, a link) or describe them. Claude checks the art, writes one cast entry per character, auditions 2–3 voices for each, and makes a 10–15 s **screen test**. Your characters are never redrawn |
| **"No characters"** | None are added. Videos use the product, a narrator, the founders or text |
| **"Create one for us"** | Claude asks 4 quick questions (what kind: person, animal, object, robot…; its job; personality in three words; who it's for). Then it **designs an original character in code**: a layered drawing with blinking eyes and lip-sync mouths, in your colours. You get **three different designs** to pick from, then three poses, a voice audition and a screen test |
| **"Not sure"** | Claude suggests three ideas that fit your product, or "none", and you pick |
| **"Use an image generator"** | Only if you have one connected and ask for it. Claude locks one reference sheet first, then checks every image matches it |

**After that:**

- Nothing is used until you approve the screen test.
- Approved characters are saved in `video-brain/CAST.md` and `video-brain/cast/<name>/`, and look and sound the same in every video.
- **Add one later** with `/product-focus-cast`:

  ```
  /product-focus-cast
  Add a character for [product]: [name], a [kind] who is the [sceptic / believer / guide / narrator]. Art is in [folder] — or create one for us. Audition 2–3 voices within [budget], then make a 10–15 s screen test with the rest of the cast and the real product.
  ```

- **Several products, each with its own mascots?** Each product's folder has its own `video-brain/CAST.md`, so they never mix. With more than one product, start each request with its name: "For [product B], …".

**Edge cases it already handles:**

- **The size of the cast:**
  - a single mascot;
  - three or more characters, with at most two talking at once.
- **The kind of character:**
  - a silent mascot (no invented voice);
  - a 3D mascot;
  - only a logo, which becomes a mascot made from its shapes;
  - one flat image, animated as a cut-out with a matched blink and mouth;
  - a sketch or photo of a toy, used as the brief.
- **Changes over time:**
  - a character joining mid-series, introduced on screen;
  - retiring a character (kept on record, never deleted).
- **Voices and languages:**
  - several languages;
  - a voice that's unavailable (it asks you, and never swaps silently);
  - a cloned voice (only your own, with consent).
- **Things it refuses or limits:**
  - a famous or another brand's character: it says no and offers an original one;
  - a cartoon of a real person: only with their consent;
  - kids as the audience: nothing scary and no pressure to buy;
  - sensitive topics: no jokes.

### Your own cartoon avatar (from one photo)

**Full step-by-step guide, with every prompt and example images: [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).** In short:

1. **Claude asks first:** whose face (yours, or someone who said yes), where the art comes from, the outfit, your on-screen handle, the voice and the video.
2. **You make the pose sheet** where it's free for you: Claude writes the exact prompt, you upload your photo to ChatGPT, Gemini or Canva and paste it. You get 8 poses on a magenta background (one finger up, pointing, thinking, shocked, waving, phone, thumbs up, wink). Already have an image API connected (for example Higgsfield)? Claude can do it there, after telling you the cost. No photo? Claude draws an original character in code.
3. **A talking strip for every pose:** first one "mouth reference" (one pose drawn 3 times: closed, open, "oh"), then one message per pose with that pose and the reference attached. Only the mouth changes, so every pose can talk with mouths drawn on that exact pose.
4. **Claude does the rest:** cuts the poses (`avatar_cut.py`), turns each strip into a talking pose with blinks (`talk_pose.py`), builds the lip-sync track from the voice (Rhubarb + `mouth_track.py`), puts the avatar in the reel (`talking-avatar.js`) with a pose per beat, motion effects and sound, checks the pace, and shows you stills before the full render.
5. **New outfit later?** Send a new sheet and new strips; the same reel re-renders with them.

```
/product-focus-avatar
Turn me into a talking cartoon presenter for [product]. Ask me your questions first. Give me the prompts one at a time: the 8-pose sheet (outfit: [a plain t-shirt in our colour]), then the mouth reference, then one talking strip per pose; I'll make them in [ChatGPT / Gemini / Canva] and save them. Then make every pose talk, lip-sync my lines in the [voice] voice, add blinks, and make a 40–50 s animated explainer reel: the payoff on frame 1, open loops, "Comment [WORD]" at the end. Show me 6 stills before the full render.
```

### UGC videos

Three ways, and Claude asks which: **your cartoon avatar** (free), **an AI creator** through a connected image and video API such as Higgsfield (cost shown first; your key stays in an environment variable and is never printed), or **you on camera** with a shot list it edits. It writes 40 hooks and picks the best. The person on screen shows the product; **it's never a fake customer review**.

```
/product-focus-ugc
Make a UGC-style video for [product] for [audience]. Ask me your questions first: which way (my cartoon avatar, an AI creator through my [provider] key, or me on camera), the hook, the voice and the budget. Write 40 hooks and pick the best 5. Keep it a demo, never a testimonial.
```

---

## 9 · Voices (listen here)

Claude can generate every voice line itself. There are 17 starter voices. Click to listen:

| Voice | Listen | Sounds like | Good for |
|---|---|---|---|
| **ameya** | [▶︎ ameya.mp3](voices/ameya.mp3) | Female, Indian English, energetic | Reels and promos |
| **aryan** | [▶︎ aryan.mp3](voices/aryan.mp3) | Male, Indian English, clear teacher | Step-by-step explainers, Hinglish |
| **deepak** | [▶︎ deepak.mp3](voices/deepak.mp3) | Male, Indian English, confident | Tech, AI and launch videos |
| **mayur** | [▶︎ mayur.mp3](voices/mayur.mp3) | Male, Indian English, calm | Calm narration, investor videos |
| **bella** | [▶︎ bella.mp3](voices/bella.mp3) | Female, American, bright and warm | Friendly product videos |
| **sarah** | [▶︎ sarah.mp3](voices/sarah.mp3) | Female, American, mature and reassuring | Trustworthy product films |

**Eleven more voices, all reading the same reel hook,** so you can compare them (lower pitch = deeper):

| Voice | Listen | Sounds like | Pitch |
|---|---|---|---|
| **bismil** | [▶︎ bismil.mp3](voices/bismil.mp3) | Male, Indian English, charismatic creator | 159 Hz |
| **brian** | [▶︎ brian.mp3](voices/brian.mp3) | Male, American, deep and warm | 117 Hz |
| **adam** | [▶︎ adam.mp3](voices/adam.mp3) | Male, American, deep and firm | 112 Hz |
| **ian** | [▶︎ ian.mp3](voices/ian.mp3) | Male, American, deep and punchy | 121 Hz |
| **liam** | [▶︎ liam.mp3](voices/liam.mp3) | Male, American, young and energetic | 125 Hz |
| **chris** | [▶︎ chris.mp3](voices/chris.mp3) | Male, American, natural, down-to-earth | 131 Hz |
| **eric** | [▶︎ eric.mp3](voices/eric.mp3) | Male, American, smooth | 163 Hz |
| **nikhil** | [▶︎ nikhil.mp3](voices/nikhil.mp3) | Male, Indian English, warm baritone | 162 Hz |
| **akshay** | [▶︎ akshay.mp3](voices/akshay.mp3) | Male, Indian English, deep and calm | 127 Hz |
| **bunty** | [▶︎ bunty.mp3](voices/bunty.mp3) | Male, Indian English and Hindi, punchy | 152 Hz |
| **lokesh** | [▶︎ lokesh.mp3](voices/lokesh.mp3) | Male, Indian English, husky | 205 Hz |

🎧 **[The first six, one after another](voices/all-six.mp3)** · 🎧 **[The eleven hook voices, one after another](voices/all-hook-voices.mp3)** · voice IDs and setup: [voices/README.md](voices/README.md)

**To switch voices,** just say so: "Use mayur for this one." Claude regenerates the lines and re-mixes.

**Where the voice comes from:**

- **ElevenLabs:** through its Claude connector or an `ELEVENLABS_API_KEY`. The free plan gives 10,000 credits a month; about 13 credits make one second of speech, so a 30 s reel costs roughly 400. Claude tells you the cost first and stays inside your budget.
- **Kokoro:** a free voice that runs on your own computer.
- **Your own recording.**

---

## 10 · Slash commands: which one for which video

| You want | Claude Code | Codex / other tools (say this) |
|---|---|---|
| Not sure, or start here | `/product-focus-videos` | "Use the product-focus-videos skill …" |
| Ideas, hooks, scripts, a series | `/product-focus-strategy` | "Use product-focus-strategy …" |
| Reel, Short, TikTok | `/product-focus-reel` | "Use product-focus-reel …" |
| Product or launch video | `/product-focus-product-video` | "Use product-focus-product-video …" |
| Investor video | `/product-focus-pitch` | "Use product-focus-pitch …" |
| LinkedIn / X founder video | `/product-focus-linkedin-x` | "Use product-focus-linkedin-x …" |
| Edit raw founder footage | `/product-focus-founder-edit` | "Use product-focus-founder-edit …" |
| Add, create or change a character | `/product-focus-cast` | "Use product-focus-cast …" |
| Make me a cartoon presenter from my photo | `/product-focus-avatar` | "Use product-focus-avatar …" |
| A UGC or creator-style video | `/product-focus-ugc` | "Use product-focus-ugc …" |

**You don't have to remember these.** `/product-focus-videos` picks the right one for you. Even without a slash command, Claude Code loads the right skill on its own when you ask for a video.

---

## 11 · Which AI tools it works with

| Tool | How |
|---|---|
| **Claude Code** (terminal, desktop app, IDE) | Installed to `~/.claude/skills`; use the slash commands |
| **Codex** | Installed to `~/.codex/skills`; say "Use the product-focus-… skill" |
| **Other Agent Skills tools** | Installed to `~/.agents/skills` |
| **claude.ai, ChatGPT, Gemini** (chat only, no skills) | Upload [`PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`](PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md) and paste the prompt from [START-PROMPT.md](START-PROMPT.md) §6. A chat can plan and script; rendering needs a tool that can run commands |

**Optional helpers** (used only if you have them):

- **ElevenLabs connector:** voices.
- **Playwright:** product captures and frames.
- **Whisper:** transcript checks.
- **Motion and design skills:** `animate`, `choreograph`, `stageshow`, `impeccable` and more. [`SKILL-MAP.md`](skills/product-focus-videos/references/shared/SKILL-MAP.md) says what each is for.

Claude does all the work with its own tools; there are no extra agents to set up.

---

## 12 · What you need on your computer

| For | You need | Check |
|---|---|---|
| Making video | **ffmpeg** with `loudnorm` | `ffmpeg -filters \| grep loudnorm` |
| Drawing frames and capturing the product | **Node 18+**, **Playwright** and Chrome or Chromium | `npx playwright --version` |
| Music, sound effects and checks | **Python 3** with `numpy`, `scipy`, `soundfile` | `python3 -c "import numpy, scipy, soundfile"` |
| Transcript checks (optional) | **Whisper** (`mlx_whisper` on Apple Silicon, or `openai-whisper`) | |
| Voices | ElevenLabs (free plan works), or Kokoro locally, or your own voice | |

The installer checks all of this and prints the exact install command for anything missing.

---

## 13 · What's in this repo

```
product-focus-videos/
├── README.md                          you are here
├── START-PROMPT.md                    every prompt, ready to copy
├── install.sh                         the one-command installer
├── AGENTS.md                          notes for AI tools working on this repo
├── PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md everything in one file, for chat-only AIs
├── AVATAR-AND-LIP-SYNC.md             the talking-avatar guide: every prompt, every step, fixes
├── skills/                            the 10 skills (this is what gets installed)
├── voices/                            the six voice samples + README
├── media/
│   ├── video/                         the 76 s launch video at the top, its preview GIF, captions, narration, notes and source
│   ├── intro-reel/                    the 47 s avatar reel, its GIF, narration, captions, the poses, the talking mouths and the source
│   ├── avatar-guide/                  the guide's example images: pose sheet, mouth reference, all 8 talking strips, a mouth check
│   └── steps/                         still frames used in this README
└── LICENSE                            MIT
```

**The installer copies only `skills/`.** The voices and media stay on GitHub, so the install stays small.

---

## 14 · Rules it always follows

1. **Only the real product.** Screens are captured from your running app or rendered from its own code, never mocked up. Features that aren't live are never shown as working.
2. **No "demo", "sample", "example" or "illustration" labels** on screen, and never the word "pitch".
3. **A hook at frame 0:** the first word is spoken at 0.0 s, and the picture is never still for more than 3 s.
4. **Sound is part of the story:** composed music, sound effects that mark something on screen, and a final mix at −14 LUFS.
5. **Characters are clearly characters,** never fake customers or fake reviews.
6. **Your approval sets the style:** approved videos are locked in `STYLE-LOCK.md` and followed every time.
7. **Never posts, commits, downloads or spends credits** beyond what you said.

---

## 15 · Questions and problems

| Problem | Fix |
|---|---|
| `/product-focus-videos` isn't found | Restart Claude Code after installing. Check `ls ~/.claude/skills` shows the 10 folders, or re-run the installer |
| "ffmpeg not found" / "no loudnorm" | Install ffmpeg (`brew install ffmpeg` on Mac, `sudo apt install ffmpeg` on Linux) |
| Playwright can't find a browser | `npx playwright install chromium` |
| A voice isn't in my ElevenLabs account | Add it from the ElevenLabs Voice Library, or say "use the closest voice I have" |
| I don't want to pay for voices | Say "use a free local voice (Kokoro)" or "no voice, text and music only" |
| I have two products | Run Claude in each product's folder; each gets its own `video-brain/` |
| I want to change an approved style | "Change the lock: [value] → [new value]" |
| I want it to stop and ask me more | In the kickoff, choose "ask at every step", or say it any time |

**License:** the code, skills and docs are MIT (see [LICENSE](LICENSE)). **Not covered by MIT:**

- **The author's face and cartoon avatar: no reuse.** The author's face, cartoon avatar and likeness are not licensed for reuse. This covers every image, pose, talking strip, mouth and look in `media/intro-reel/avatar/` and `media/avatar-guide/`, and the videos and GIFs that show the avatar. They are included only so you can see how the method works. All rights are reserved: do not copy, edit, retrain on, animate, or publish them, and do not use the avatar or the author's likeness in your own videos or present it as yours. Make your own avatar from your own photo, with the prompts in AVATAR-AND-LIP-SYNC.md.
- **Voice audio:** `voices/`, the narrations and the videos' voice tracks were generated with [ElevenLabs](https://elevenlabs.io) and follow ElevenLabs' terms. Make your own lines with your own account.
