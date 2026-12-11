# Motion effects for animated explainer reels (any product)

A toolbox of 18 effects that work in the HTML → frames pipeline. **Pick the ones that explain a line; never stack them all.** Each effect should mark a change in meaning (a new idea, an objection, a proof, a step). Use the brand's colours and type, and transform/opacity for movement.

| # | Effect | What it is | Good for |
|---|---|---|---|
| 1 | **Kinetic words** | Headline words pop in one by one on the voice (scale 0.5 → 1 with a slight overshoot) | Hooks and section titles |
| 2 | **Accent highlight** | One phrase in a contrasting italic serif with a marker bar that wipes in behind it | The word that carries the idea |
| 3 | **Stamp slam** | A big rotated stamp drops from 2.5× to 1× in 0.2 s, with confetti, a ring shockwave and a short camera shake | "free", "approved", "done" |
| 4 | **Halftone wipe** | A diagonal band of dots sweeps across on a cut | Section changes |
| 5 | **Glitch bars** | 3–4 frames of coloured horizontal bars that jitter sideways | Hard cuts, a "wait, what?" |
| 6 | **Snap zoom** | The whole frame zooms ~6% in a few frames and eases back | Accent words, a punchline |
| 7 | **Camera drift** | A slow push-in plus a gentle float of the whole stage | Always on, under everything |
| 8 | **Pose swap + walk** | The presenter changes pose on the beat with a small squash-pop, and slides between positions per section | Every few seconds with a presenter |
| 9 | **Flap cards** | Cards fold down from the top in 3D, one by one | Options, formats, features |
| 10 | **Sticker slap** | A tilted sticker or chip slaps on with an overshoot | Labels, handles, "new" |
| 11 | **Phone or window frame** | A real capture inside a device or window frame | Showing the real product |
| 12 | **Typing terminal** | A command types character by character with a blinking cursor, then results tick in | "One line does it", how it works |
| 13 | **Checklist ticks** | Rows slide in and a green tick pops on each | Answers to an objection |
| 14 | **Counter** | A number counts up to its value | Real numbers only |
| 15 | **Particles** | Soft dots drift upward in the background | Gives life to still moments |
| 16 | **REC corners + step chips** | Viewfinder corners, a "// 03 — first" label and progress dashes for the sections | Orientation in a 30–45 s reel |
| 17 | **Before/after split** | The frame splits with a moving divider | Changes, upgrades |
| 18 | **Orbit** | Small icons circle around the central object | "Works with everything", plenty |

Also useful: an **objection bubble crossed out** (a speech bubble with the doubt, a red strike line that draws across), a **comment box typing the keyword** for the CTA, and a **waveform** that moves only while the voice speaks.

## Sound events

Every visible event gets one short sound: cut → whoosh + a glitch tick; word or chip pop → pop; stamp → thump + impact; typing → soft clicks; tick → ding; number or money → coin. Under it, a 120 bpm bed ducked under the voice (`mix.sh`, MUSIC_DB −20). The sounds are synthesised in `tools/sfx_kit.py`.

## The pace check

- Something changes **at least every 1 s** in an animated explainer (2–3 s is fine for calmer formats). Run `check.sh video.mp4 1`.
- The **first 2 s are never still,** and the hook's text is fully readable on frame 1.
- **Safe zones** for 1080×1920: keep text out of the top 220 px, the bottom 420 px and the right-hand 140 px icon column.
- **Look at stills first:** render 6–12 stills at key moments and check them before a full render.

## One-prompt reel (a template the user can paste)

```
Make a 9:16, [35–45] s animated explainer reel about [product] for [audience], presented by [my avatar / character / no presenter].
HOOK: [the payoff in one line], on screen from frame 1.
STRUCTURE: hook → [2–3 objections, each crossed out and answered with proof] → how it works → CTA "Comment [WORD]" (+ [link] on the last frame).
LOOK: [the brand's background, accent colour, type]; captions above the presenter with the spoken word highlighted.
MOTION: choose from MOTION-EFFECTS.md; something changes every second; first 2 s never still; respect the safe zones.
SOUND: [voice]; a ducked 120 bpm bed; one SFX per on-screen event; −14 LUFS.
PIPELINE: ask me your questions first, show 6 stills before the full render, then render, mix, check and show me v1.
```
