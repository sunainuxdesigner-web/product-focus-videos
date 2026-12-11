# Product Focus Videos

**Agent skills for making videos about your product, with your real product on screen.** Install them in Claude Code, Codex or any tool that supports Agent Skills, then ask for a video:

| Format | What you get |
|---|---|
| 📱 **Instagram reel** (and Shorts) | A recurring character-skit series: a hook at frame 0, open loops that keep people watching, sound effects that mean something, composed music, the real product, and a "Comment WORD" call to action |
| 💼 **LinkedIn / X video** | A founder-led "Day N of 10" series: real founders, real customer conversations, the real product, captions, and the post text |
| 📈 **Investor video** | A video you can send cold by email: the founders open it, it hooks in 30 s, the whole idea lands in 90 s, and it closes on "Let's talk" |
| 🎬 **Product video** | An explainer, feature or launch video told as a short story with stakes, in 16:9 and 9:16 |
| ✂️ **Founder edit** | Your raw phone recordings turned into a clean edit: transcripts, cuts on word boundaries, levelled voice, name cards, captions |
| 🎭 **Characters and mascots** | A cast for each product, saved in a file: add a character, audition their voice, screen-test them, and keep them consistent across every video |

**What makes it different:**

- **The product on screen is always real:** captured from your running app or rendered from its own components, never mocked-up UI. The skills also refuse "demo" or "example" labels and unreleased features shown as working.
- **Claude does the whole job:** it asks a few questions once, then captures, scripts, generates the voices, composes music and SFX, renders, checks its own work and fixes it. You approve at the points you choose.
- **Approved videos become the standard.** The pattern you approve is saved in `video-brain/STYLE-LOCK.md`, and every later video in that format follows it.
- **Built in code:** HTML → Playwright → ffmpeg, with music composed in code too, so nothing needs a licence.

## Install (one command)

```bash
curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash
```

Or from a clone:

```bash
git clone https://github.com/sunainuxdesigner-web/product-focus-videos.git && cd product-focus-videos && ./install.sh
```

**What the installer does:**

1. It finds the AI tools on your machine and installs all 8 skills for each one:
   - Claude Code: `~/.claude/skills`;
   - Codex: `~/.codex/skills`;
   - Agent Skills tools: `~/.agents/skills`.
2. If you already have a skill with the same name, it keeps it as a backup.
3. It checks the video tools (ffmpeg, Node + Playwright, Python + numpy/soundfile). It tells you what's missing and never installs anything itself.
4. It says **"✅ Everything is done"**, then offers to open Claude Code or Codex in your current folder with a kickoff prompt. **Run it from your product's folder** so it can start right away.

**Options:**

| Flag | Does |
|---|---|
| `--claude` / `--codex` / `--agents` | Install only for that tool |
| `--project [DIR]` | Install into one project (`DIR/.claude/skills` + `DIR/.agents/skills`) instead of your home folder |
| `--start claude\|codex\|none` | Choose what opens after installing |
| `--yes` | Ask nothing |
| `--uninstall` | Remove the skills |

Pass flags through curl like this: `curl -fsSL …/install.sh | bash -s -- --codex --start codex`.

**Other AI tools** (claude.ai, ChatGPT, Gemini, Cursor without skills): upload `PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md` and paste the prompt from [START-PROMPT.md](START-PROMPT.md).

## Use

**Open your product's repo in Claude Code or Codex and run `/product-focus-videos`.** (In Codex, say "Use the product-focus-videos skill".) The full first prompt, and one prompt for each kind of video, are in **[START-PROMPT.md](START-PROMPT.md)**.

**What happens:**

1. **Brand brain.** It builds one for your product from your repo and live site: name and pronunciation, colours, fonts, logo, audience, what's live today and what isn't.
2. **Kickoff questions,** asked once in one message, each with a suggested answer:
   - platform and length;
   - look and feel;
   - voice;
   - characters;
   - where to capture the product;
   - **how much it does on its own** (full auto, script gate, or every step);
   - your **credit budget**.
3. **Build:** script, real-product captures, voice, music, render.
4. **Self-review loop:** loudness, still stretches, frame sheet, transcript, banned words, the quality gate. It fixes what it finds, for up to 3 rounds, before you see anything.
5. **Your rounds:** v2, v3 … each with a changelog, until you approve.
6. **Lock:** the approved pattern goes into `video-brain/STYLE-LOCK.md`, and every later video matches it.

**It never posts anything,** never commits unless you ask, and stays inside your credit budget.

## The skills (slash commands in Claude Code)

| Command | Use it for |
|---|---|
| `/product-focus-videos` | **Start here.** Asks the kickoff questions and routes any request. Holds the rules, workflow, cast guide, craft guide, pipeline, sound, skill map, templates and tools |
| `/product-focus-strategy` | **Before you build:** series plans, hooks, timecoded scripts and cut lists, captions, hook A/B tests, retention-graph diagnosis, the quality gate |
| `/product-focus-reel` | Instagram reels, Shorts, TikTok: character skits, real moments, founder talking heads, faceless explainers, numbered lists |
| `/product-focus-product-video` | Product, explainer, feature and launch videos |
| `/product-focus-pitch` | Investor videos sent cold |
| `/product-focus-linkedin-x` | LinkedIn and X founder videos, plus the post text |
| `/product-focus-founder-edit` | Editing founders' raw recordings |
| `/product-focus-cast` | Adding, voicing, screen-testing and retiring characters and mascots |

**Characters and mascots** are kept per product in `video-brain/CAST.md`, so products with their own mascots never get mixed up. The rules cover the edge cases:

- a solo mascot, or three or more characters;
- a silent or 3D mascot;
- several languages;
- a character joining mid-series, or being retired;
- missing art, or a voice that isn't available.

**What each skill folder contains:**

- `SKILL.md`;
- `references/shared/`:
  - guides: `RULES.md`, `WORKFLOW.md`, `CAST.md`, `SHORT-FORM-CRAFT.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md`, `BRAND-BRAIN-TEMPLATE.md`;
  - `tools/`: `render-film.mjs`, `mix.sh`, `check.sh`, `synth_kit.py`, `sfx_kit.py`, `distractatron.py`;
- `references/templates/`: `script-sheet.md`, `series-plan.md`, `episode-brief.md`, `video-brief.md`, `style-lock.md`.

## The craft behind it

`references/shared/SHORT-FORM-CRAFT.md` holds the principles, in our own words, from studying top-performing short videos line by line and frame by frame:

- **the hook:** picture, title and voice on one idea at frame 0; context, then a lean (proof, pain, benefit or surprise), then an optional snapback;
- **the body:** seven structures (story arc, script format with a lock-in zone and re-hooks, lead + open loops, the dopamine loop, numbered list, branded story, sell the after);
- **retention:** what an early drop, a middle decline and an end cliff each mean;
- **the edit:** safe zones, a change every 2–3 s, every cut adds information, captions, proof inserts, lighting;
- **sound:** first word at 0 s, pace by format, music by job and level;
- **series:** what makes people follow;
- **writing:** no AI-sounding words;
- **a 10-point quality gate,** and "one or two techniques per video, never all of them".

## Works best with (optional)

The skills name other skills for motion and polish and use them only if they're installed: `animate`, `choreograph`, `gestures`, `emil-design-eng`, `review-animations`, `apple-design`, `stageshow` (for framing real captures only), `impeccable`, `playwright-cli`, `dataviz`, and the Remotion skills. `references/shared/SKILL-MAP.md` explains what each one is for.

## Requirements

- **For rendering:**
  - ffmpeg with `loudnorm`;
  - Node 18+ with Playwright and Chromium;
  - Python 3 with numpy, scipy and soundfile;
  - optionally Whisper (`mlx_whisper` on Apple Silicon, or `openai-whisper`) for transcript checks.
- **For voices:** any text-to-speech service you have, such as ElevenLabs, or Kokoro run locally. The skills ask before spending credits.

## License

MIT. See [LICENSE](LICENSE).
