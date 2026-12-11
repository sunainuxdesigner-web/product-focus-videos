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
