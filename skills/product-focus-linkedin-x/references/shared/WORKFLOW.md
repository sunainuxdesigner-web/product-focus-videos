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
