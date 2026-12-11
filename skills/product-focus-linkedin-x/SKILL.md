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
