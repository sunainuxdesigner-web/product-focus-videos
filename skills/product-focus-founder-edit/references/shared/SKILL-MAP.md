# Which skill to use, for which job (any product)

The list below is the set this pack was built with. **On every machine or project, run `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` first and drop every row whose skill isn't there.**

Use only the skills below. **If a skill isn't in this table, it isn't installed:** don't pretend to use it, and don't invent its rules. Check with `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` when in doubt.

The pipeline in `PIPELINE.md` (HTML page → Playwright frames → ffmpeg) is the default. Skills help you **design and check** what goes on the page. They never replace the product's brand (from the brand brain) or the real-product rule.

## The map

| Need | Skill (location) | How to use it here | Don't |
|---|---|---|---|
| Series, hooks, scripts, cut lists, captions, hook tests, retention diagnosis, the quality gate | `product-focus-strategy` (this pack) | Run it before any format skill; it writes the script sheet the format skill builds from | Skip the founder's OK on the script sheet |
| Strategy, hooks, scripts, captions, posting plan, quality gate for any short video | `short-form-video-engine` | Its `templates/brand-brain.md` and `video-brief.md`, and its references: hooks, scripts, formats, sound, platforms, quality-gate. Run its quality gate on every reel | Let its generic advice override the founder's rules |
| Your own cartoon avatar from a photo, lip-synced presenter, animated explainer reel | `product-focus-avatar` (this pack) + `MOTION-EFFECTS.md` | Consent first; pose sheet → `avatar_cut.py` → a talking strip per pose → `talk_pose.py` → Rhubarb + `mouth_track.py` → `talking-avatar.js` | Make an avatar of someone who hasn't agreed |
| UGC: cartoon avatar, AI creator via a connected API, or you on camera | `product-focus-ugc` (this pack) | Ask the route, write 40 hooks, budget before any paid call | Fake testimonials; printing an API key |
| Motion for one element (entrances, pops, a button press, a card landing) | `animate` | Decide purpose, property, curve, duration. Use the brand brain's motion tokens (a good default: 140/220/420 ms, `cubic-bezier(.2,.7,.2,1)`), transform/opacity only | Animate layout properties |
| Several elements moving together (lists landing one by one, a phone and its caption, the CTA group) | `choreograph` | Stagger, overlap and what stays still | Move everything at once |
| "Framer Motion / Motion" style springs and gestures ("free motion") | `animate` + `choreograph` + `gestures` | These cover the Motion (Framer Motion) library's way of thinking: springs, interruptible motion, drag. **There is no separate "free motion" or "framer motion" skill installed** | Claim a skill by that name |
| Premium polish, Emil Kowalski's craft ("Emil" skills) | `emil-design-eng` (philosophy) and `review-animations` (strict review against Emil's bar) | Review every animated page before rendering | Skip the review on a CTA or a tap |
| Apple-like fluid, physical motion, springs and materials | `apple-design` | Phone and sheet motion, momentum, depth | |
| Find where motion would help a still stretch | `find-animation-opportunities` (read-only) | Run it on the page when `distractatron.py` flags a still gap | |
| Critique existing motion; plans to fix it | `review-animations`, `improve-animations` | After the first render | |
| Jank or dropped frames in the page | `animation-performance` | Composite-only properties | |
| Name an effect | `animation-vocabulary` | | |
| Framing around **real** product captures (phone frame, browser window, cursor walkthrough, bento of real screens) | `stageshow` (`.claude/skills/stageshow`, see its `references/looks.md`) | Use its frames, masks, crops and cursor choreography **around real captures**, mapped to the brand's tokens | **Never use its faux UI as the product.** Every screen inside the frame must be a real capture or the app's own component (real-product rule) |
| Technical anatomy or spec sheet film | `dimensional-drawing` → `dimensional-drawing-motion` | Only for a physical or component anatomy piece | |
| Visual quality of a page or frame | `impeccable` (`critique`, `polish`, `audit`), `ui-review` | Critique the frame sheet like a designer | Let it restyle the brand |
| A different art direction for a marketing piece | `design-taste-frontend`, `oil-ui` | Explore, then map back to the brand's tokens | Import its system wholesale |
| Remotion (React video), when a video is built in Remotion instead of the HTML pipeline | `remotion-best-practices` (router), `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-multimedia`, `remotion-elements`, `remotion-render`, `remotion-studio`, `remotion-docs`, `remotion-interactivity`, `remotion-upgrade`, `remotion-license` | Only when the founder asks for Remotion or a new project starts in it. **Check `remotion-license` before any commercial render** | Mix Remotion and the HTML pipeline in one video |
| Browser automation for captures | `playwright-cli` (`~/.claude/skills/`) and the repo's own capture scripts | Capturing the real app | Sign in with real customer accounts (use a sample workspace or local dev) |
| Data visuals (market size, numbers on screen) | `dataviz` (a built-in skill) | Investor charts, with every number sourced | Invent figures |
| Brand identity | `brand-identity` | Only for deliberate brand work, never as a side effect of a video | |

## Skills the founder named that are NOT installed

| Name the founder used | What it actually is | Status | What to do instead |
|---|---|---|---|
| "UI mockup video" | `ui-mockup-video` from the MIT-licensed repo `github.com/jerelvelarde/demo-skills` | **Not installed** (the 11 Dec audit reviewed it and didn't install it) | `stageshow` for the framing + `animate`/`choreograph` for the action → state change → result sequence, with **real captures inside**. Install it only if the founder asks; that's a download, so ask first |
| "SaaS product video demo" / launch video | `launch-video` from the same `demo-skills` repo | **Not installed** | `product-focus-product-video` (this pack) + `short-form-video-engine` + the Remotion skills |
| "free motion" | Most likely "Framer Motion" (the Motion library) | No skill by that name | `animate`, `choreograph`, `gestures` |
| "Emily Covers Slicky" | Emil Kowalski's skills | Installed as `emil-design-eng`, `review-animations` (and `animate`/`choreograph`/`gestures` follow the same school) | Use them |

## Retired

- **Cardboard** (the `.cardboard` editor, `cb` CLI): retired by the founder on 11 Dec 2026. Never use it for these videos, even where it is still installed.

## Not for video

Native iOS/Swift skills, product-code skills, `awwwards-*` (web references only; never copy a site), `token-mapping`, `migrate-design-system`, `build-design-system`.
