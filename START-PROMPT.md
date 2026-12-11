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
