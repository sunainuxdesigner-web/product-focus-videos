# Characters and mascots (the cast)

Use this whenever a video has a recurring character: a skit duo, a mascot, a 3D character or a narrator with a face.

**Each product has its own cast.** A business with several products keeps one cast file per product and never mixes them. The `product-focus-cast` skill adds, edits and retires characters. Every format skill reads the cast before it scripts.

## Where the cast lives

- **The cast file:** `video-brain/CAST.md` in the product's repo, next to `BRAND-BRAIN.md`.
- **Art:** `video-brain/cast/<character-id>/`.
- **Several products in one repo:** `video-brain/<product>/CAST.md`.
- **Always confirm the product first.** Ask "Which product is this video for?" before loading a cast. Never assume the product from the character's name.

## One entry per character

```
### <Display name>  (id: <lowercase-id>, product: <product>, status: active | retired | draft)
- Kind: human cartoon | animal | object/mascot | 3D character | abstract shape | real person (consented)
- Role in the story: sceptic | believer | guide | narrator | comic relief | customer-type stand-in (never a fake real customer)
- One-line personality, plus 3 traits, and what they would never do or say
- Look: approved art files (paths), the poses/expressions available, the colours they own, scale on a 1080×1920 frame
- Voice: provider + voice_id + model, pitch/speed/style settings, language(s), accent, a 1-line sample read, or "silent" (speaks only through captions, sounds or gestures)
- Catchphrase(s) (optional, used sparingly) and words they never use
- Relationship to the other characters (who teases whom, who explains)
- Allowed formats: reel / product / investor (bridge only) / LinkedIn / none
- On-screen rules: where they stand, how they enter and leave, shrinking to a corner avatar when the real product is on screen
- Consent and rights: who owns the art, licence, consent if a real person, date approved
- Series they belong to, and first episode
```

## Rules for every character

1. **Characters are clearly characters.** A character is never presented as a real customer, a real review or a real result. When a character speaks a customer's words, the words come from real feedback that the founder confirmed. Otherwise they're the character's own lines.
2. **Approved art only.** Use the files listed in the cast entry.
   - Never redraw, restyle or "improve" a character.
   - Create a new character (in code or with an image generator) only when the founder chose "create one" (see "Three ways to get a character"), and use it only after they approve it and it's in the cast.
   - A missing pose or expression is a question, not a drawing.
3. **One voice per character, locked.** Generate every line with the same voice_id, model and settings, and audition before the first episode. A character's voice never changes mid-series unless the founder says so; then re-voice that series and log it.
4. **One character speaks at a time.** Each line has a speaker id. Mouths or emphasis follow only that character.
5. **The real product stays the hero.** During product shots the characters step aside (corner avatars or off screen). They may point at, tap or react to the real screen; they never cover it.
6. **No borrowed characters.** Never use or resemble another company's mascot, a film or cartoon franchise, a celebrity or a real public figure.
7. **Consistency beats novelty.** Size, position, colours, voice, catchphrases and the stage stay the same across episodes. Only the situation and the hook change.
8. **Products never mix.** A character from one product never appears in another product's video, unless the founder explicitly makes a crossover and both casts record it.

## Three ways to get a character

Ask this in the kickoff (`WORKFLOW.md` §1A, question 5), and again whenever someone asks for a character video and the cast is empty.

| The founder says | What you do |
|---|---|
| **"We have characters"** | Ask for the files, or a link or description. Check them (see "Check the art" in `product-focus-cast`). Write one cast entry each with `status: draft`, audition the voices, run the screen test, then set `active`. Never redraw them |
| **"No characters"** | Don't add any. Use the product, a narrator, the founders or text. Don't ask again unless they bring it up, or a format needs one (then offer once) |
| **"Create one for us"** | Ask the four quick questions: kind, job next to the product, personality in three words, audience. Then design an **original** character **in code**: a layered SVG rig with body, head, eyes that blink, brows, and 6–9 mouth shapes for lip-sync, drawn from simple shapes in the product's colours. Show a sheet of **three different directions** (shape, proportion, colour) on the product's light and dark backgrounds. The founder picks one; refine it into front, three-quarter and one action pose. Then run the voice audition and the screen test |
| **"Not sure"** | Suggest three ideas that fit the product and audience (for example: a sceptical owner and a believing helper; a small mascot built from the logo's shapes; no character, with the founder on camera), each in one line with why. Let them pick, or choose "none" |
| **"Make me into a cartoon" (own photo)** | Follow `product-focus-avatar`: consent first, Claude writes the 8-pose sheet prompt, the founder makes the sheet in any free image AI (or a connected API), `tools/avatar_cut.py` cuts it, then one talking strip per pose (closed / open / oh, from the image AI) goes through `tools/talk_pose.py` so every pose talks with its own drawn mouths. The approved avatar gets a cast entry like any character |
| **"Use an image generator"** | Only if a tool is connected and the founder asks for it. First lock one reference sheet (front, side, back, 4 expressions), then generate every pose from that sheet. Check consistency yourself (face, colours, proportions) before showing anything, and reject drifting images. The approved sheet becomes the cast's art |

**When Claude creates a character:** it's original, never a lookalike of a known mascot or franchise. The design is a proposal until the founder approves it. The approved files are saved in `video-brain/cast/<id>/` (the SVG rig, a PNG of each pose, and the sheet), and are never redrawn after that.

## Adding a new character

When the founder says "add a character", ask these together, in one message, with suggested answers:

1. Which product is it for, and which series or formats?
2. What's their name, what kind of character are they, and what's their role next to the existing cast (sceptic, believer, guide, narrator…)?
3. What's their personality in three words, and what would they never say?
4. **Art:** do you have approved art (files, poses, expressions, a 3D model or turnaround), or should I list the exact poses we need for you to commission?
5. **Voice:** pick from 2–3 auditioned voices, a shifted version of an existing cast voice, or silent?
6. **Language and accent?**
7. Should they replace someone, join the existing duo, or start their own series?
8. **Rights:** who owns the art, and if it's based on a real person, do we have their consent?

**Then:**

1. Write the entry with `status: draft`.
2. Run a 10–15 s **screen test**: the new character with the existing cast, one line each, at the final size, with the real product run.
3. Show it to the founder. Only an approved screen test changes the status to `active`.
4. Log it in the brain's decision log.

## Edge cases (decide these, never improvise them)

| Situation | What to do |
|---|---|
| **One character only** (a solo mascot) | Use a narrator-and-mascot structure, or the mascot talking to the camera. The open loops come from on-screen questions instead of a second character |
| **Three or more characters** | At most two speak in any one beat. Each speaker gets a different screen side and a name tag in the first episode. Give the new one a clear job, or the scene gets crowded |
| **A silent or non-speaking mascot** (a 3D logo, an object, an animal) | It communicates through expressions, gestures, sound cues and captions. A narrator or a second character does the talking. Never invent a voice for it |
| **A 3D or animated mascot** | Use only renders or animation clips the founder supplies or approves (turntables, poses, loops). Light and place it to match the product's look; check the edges on both light and dark stages |
| **Characters in several languages** | The same voice_id with a multilingual model, or a second voice approved per language. The subtitle language follows the platform's audience. Re-audition the name's pronunciation in each language |
| **A character added in the middle of a series** | Introduce them on screen, with a name tag and one line of "who I am" in their first episode. The existing cast reacts. Never assume viewers know them |
| **Retiring or replacing a character** | Set `status: retired` with the date and reason. Never delete the entry. Don't show them again unless the founder says so, and never re-voice old episodes |
| **The founder asks for a crossover** (a character from another product) | Confirm it's on purpose. Both products' casts record the crossover. Each product's brand and real product stay separate in the frame |
| **Art is missing a pose, angle or expression** | Ask. Offer the closest existing pose or a camera framing that avoids it. Never draw or AI-generate it silently |
| **Kids or a vulnerable audience** | No scary, mocking or unsafe actions. No pressure-to-buy lines. Characters don't ask viewers for personal data |
| **A real person as a character** (a founder playing a role) | Label it as a skit. Get consent on file. Never present it as an unscripted customer moment |
| **The voice provider or voice is unavailable** | Stop and tell the founder. Offer the closest audition. Never swap voices silently |
| **The character's catchphrase gets repetitive** | Use it at most once per episode, and not in every episode |
| **Sensitive topics** (health, money, religion, politics) | Characters don't joke about them, and they make no claims about them beyond what the product does |
| **The founder has only a logo** | Offer a mascot built from the logo's shapes and colours (proposal sheet first), or no character |
| **The founder has one flat image** (no layers, one pose) | Animate it as a cut-out: gentle bob, squash on emphasis, a blink and mouth overlay drawn to match. Ask for layered art or more poses for a longer series. Never redraw the face |
| **The founder sends a sketch or photo of a costume or toy** | Treat it as the brief. Propose a clean code-drawn version that keeps its features, and use it only after approval |
| **The founder wants a famous or another brand's character** | Say no, explain rule 6, and offer an original character with the same energy |
| **The founder wants a cartoon of themselves or a real person** | Only with that person's consent, recorded in the cast entry. Label skits as skits. Use their own voice only if they record it or consent to a clone |
| **The founder wants a cloned voice** (their own) | Only their own voice, with their consent and a voice slot on their account. Otherwise pick from library voices |
| **The founder changes their mind about a character mid-series** | Retire it (never delete it), introduce the replacement on screen, and update `STYLE-LOCK.md` |
| **The voice doesn't support the character's language** | Audition a multilingual model or a second voice for that language. Never ship a mispronounced line; check it with a transcript |
| **A character conflicts with the product's brand look** | The brand wins. Place the character on the product's colours; don't recolour the product to suit the character |

## How each format uses the cast

| Format | Characters |
|---|---|
| Instagram reel or Short | The main use: a skit series with the cast. In product runs, they become corner avatars |
| Product video | Optional host or guide: an intro line, reactions, an outro. The real product fills the screen |
| Investor video | Only as a short bridge between chapters or in a product clip. The founders present, and characters never state numbers |
| LinkedIn / X | Usually none. Founders are the voice. A character may appear in a clip that's reused from a reel |
| Founder edit | None, unless the edit inserts a reel clip |
