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
