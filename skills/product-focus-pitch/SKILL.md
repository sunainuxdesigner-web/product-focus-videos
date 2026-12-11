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
