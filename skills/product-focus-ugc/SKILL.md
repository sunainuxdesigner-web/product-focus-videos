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
