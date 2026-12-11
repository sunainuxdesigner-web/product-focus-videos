# Video rules for any product (every format, every time)

How every video gets made (ask → build → self-review → founder rounds → style lock) is in `WORKFLOW.md`; characters are in `CAST.md`. These rules are product-agnostic and were learned making a real startup's reels, product films and investor videos. The product's own **brand brain** (`BRAND-BRAIN-TEMPLATE.md`, filled in) supplies the specifics. **If the brain is missing or blank on something a video needs, ask the founder; never guess.**

## 0 · The real-product rule (the strictest one)

**Every product screen in every video is the real product.** This includes cartoons, skits and reels.

- **Allowed:**
  - Captures from the running app (live, its sample workspace, or local dev).
  - The app's own components rendered from its source.
  - Earlier captures checked against the live app.
- **Never:**
  - Invented or "faux" screens presented as the product.
  - Mockup generators or AI-drawn UI.
  - Features that aren't live, shown working.
  - Fake numbers, customers, reviews or testimonials.
- **Framing around a real capture is fine:** a device frame, browser chrome, a cursor, a zoom, a highlight or a callout. Changing what the screen says is not.
- **A screen the story needs that doesn't exist** means you stop and ask.
- **Before every script,** re-check what is live: the brain's "LIVE today" list, recent commits, the live site.

## 1 · Brand

- **Only the brain's colours, fonts and current logo.** Never invent brand colours, and never show a retired logo.
- **Pronounce the product name as the brain says.** Spell it phonetically in TTS text if needed, and check every take.
- **One tagline,** the brain's.
- **A skill's or tool's house style never replaces the brand.**

## 2 · Honesty

1. **Every number has a source;** no source, no number.
2. **Never label a founder or team member as a customer.**
3. **A skit is a skit;** characters are clearly characters.
4. **Drawn or AI faces never stand in for real customers;** use real photos or clearly fictional characters.
5. **Never use footage** that describes the product breaking a platform policy (e.g. review gating).
6. **Name or tag people only with their consent.**
7. **Investor application videos** that ask for "founders talking" (e.g. YC) are never produced or edited.

## 3 · On screen

1. **No "demo", "sample", "practice preview", "example" or "illustration" wording** anywhere: UI badges, overlays, subtitles, voice or CTA. Crop badges out; never paint over UI.
2. **Investor videos never say "pitch", "pitch deck" or "pre-seed pitch".**
3. **Avatars.**
   - The brand's characters or mascots may host reels, product videos and investor videos, clearly as characters. In product moments they shrink to corner avatars; in investor videos the founders stay the presenters.
   - **Customer avatars are real, licensed photos.** Never initials circles ("PR", "SM"); never AI or drawn faces as customers.
4. **Nothing overlaps or crops badly.** The tap lands exactly on the button it presses.
5. **One focal component per shot,** shown whole with margins.
6. **Every chapter gets a spoken intro,** ideally a question.
7. **Real platform icons** when talking about platforms.
8. **The CTA is a clickable-looking button** in the brand's CTA colour, clicked by a cursor.
9. **Text, faces and buttons stay inside the platform safe zone.** For 9:16: x 60–1020, y 285–1635. Text hook in the top third, eyes near the middle, captions lower-middle, nothing under the right-hand buttons.

## 4 · Attention (the dopamine loop)

1. **Frame 0 is complete:** motion, the hook line on screen, and the voice saying the same idea at 0.0 s. Picture, title and voice must each carry the idea alone (the mute test and the eyes-closed test). No logo intro on social.
1a. **The lean inside 3 s:** proof, a pain, a benefit or a surprise. For anything over 25 s, a lock-in promise of what's coming by ~8 s.
2. **Something new every 2–3 s** (a cut, an element landing, a pill changing, a camera move). Check with `tools/distractatron.py`. **Every cut adds information;** no logo stings or unrelated B-roll.
3. **Open loops:** pose a question on screen and answer it a few seconds later; open the next straight away.
4. **A visible progress device:** numbered chapter tags, a counter, a timer.
5. **Re-hook every 5–8 s.**
6. **Answer every question you opened** before the CTA.
7. **One CTA,** aligned with what the video just gave, and someone ready to deliver it.
8. **One or two techniques per video,** chosen on purpose from `SHORT-FORM-CRAFT.md`, with a note of how each changes the edit. Never stack every trick.

The full craft (hook shapes, story structures, retention diagnosis, series design) is in `SHORT-FORM-CRAFT.md`.

## 5 · Sound

- **Music and SFX composed in code** (`tools/synth_kit.py`, `tools/sfx_kit.py`) unless the founder supplies licensed tracks. Never rip music from a reference.
- **The voice leads.** Music is ducked under it (−20 dB for talky reels).
- **SFX have meanings** (see `SOUND.md`). Use them consistently; no constant whoosh.
- **Levels:** each voice line at −16 LUFS; the final file at **−14 LUFS**, true peak ≤ −1.5 dBTP.

## 6 · Working rules

- **Never post.** Deliver the files privately; the founders post.
- **Don't commit** unless asked.
- **Ask before any download** (file, source, size), and **before spending TTS credits** beyond re-takes.
- **Keep private data private;** never send personal details to outside services.
- **Reference videos from other creators** are studied for principles only. Downloads stay private and are deleted after analysis; never reuse their footage, audio, scripts or look, and never put their frames in a deliverable or a public repo.
- **No AI-sounding words** in scripts, captions or on screen (seamless, delve, game-changing, unlock, elevate, leverage…; see `SHORT-FORM-CRAFT.md` §7).
- **Verify before claiming:** frame sheet, attention check, loudness, a transcript of the final mix, a banned-word grep, a real-product audit.
- **Log every decision and every delivered video** in the product's brain.
