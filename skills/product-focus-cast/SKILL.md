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
