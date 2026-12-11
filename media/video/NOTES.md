# Launch video (16:9): notes and real-product sources

**What it is:** the GitHub and LinkedIn launch and introduction video for Product Focus Videos. It's 76 s at 1920×1080 and 30 fps. It uses the same hook and style as the Instagram intro reel (`../intro-reel/`), in landscape, and it explains how to use the skills in three steps.

**Files**
- `product-focus-videos-launch.mp4` is the master (LinkedIn, YouTube, the README).
- `product-focus-videos-launch-mobile.mp4` is a smaller copy for WhatsApp.
- `launch-video.srt` holds the captions, which are also burned in.
- `narration.mp3` is the voice.
- `source/` holds the page (`film.html`), the data (`data.js`: poses, mouth track and word timings), `score.py`, the real screenshots in `shots/` and the frames from earlier videos in `thumbs/`.

**Voice:** Bismil (ElevenLabs, eleven_v4). The take cost 1,097 credits and runs 71.5 s. Word timings come from local Whisper (large-v3-turbo), matched to the script. The mouth track comes from Rhubarb with loudness (`mouth_track.py`), giving 368 mouth changes.

**Script**
> Claude made this entire video. I didn't edit a single frame. Wild, right? Stay, I'll show you exactly how, and how you can do it too. It's called Product Focus Videos: ten free Claude skills that make videos about your product. Reels, product launches, investor videos, LinkedIn videos, and even a talking cartoon of you, like me. Here's how to use it. Step one: install it with one command. Paste this line in your product's folder, or just ask Claude to install it for you. Step two: ask for a video. Type slash product focus videos, and say what you want. It reads your app, captures the real screens, and asks you a few questions first. Step three: it builds everything. The script, the voice, the music, every frame in code, and it lip-syncs your cartoon on every syllable. Then it checks its own work: loudness, pace, and that only your real product is on screen. You give notes, it fixes them. Approve it once, and every next video keeps your style. It works with Claude Code, Codex, and other agent tools. It's free and open source on GitHub. Install it today, and make your first video.

**Beats**

| Time | Beat | On screen |
|---|---|---|
| 0–9.5 | Hook | The headline at frame 0, real frames from earlier videos fanned out, a 0 FRAMES EDITED stamp, the "stay, here's how" loop pill |
| 9.5–22 | What it is | The live GitHub repo page, then five format cards on the words |
| 22–31 | Step 1: install | The real install line typed, the real installer output, the README's "let Claude install it" block ringed |
| 31–42 | Step 2: ask | The real slash command typed, three ticks, the README's real kickoff questions table |
| 42–51.5 | Step 3: it builds | Script, voice, music, frames and lip-sync cards, each on its word; the lip-sync card shows the real mouth track |
| 51.5–63 | It checks | The real check.sh numbers from the intro reel, notes v1→v3 (real notes from making the reel), APPROVED, the STYLE-LOCK card |
| 63–76 | Get it | Claude Code, Codex, other agent tools; "free & open source"; the repo page; the install line and the GitHub URL (end card) |

**Real-product sources:** every screen is real, captured on 2026-12-12.

| Shot | Source | Claim it supports |
|---|---|---|
| `shots/repo.png` | The live https://github.com/sunainuxdesigner-web/product-focus-videos (Playwright, 1440×900 @2x) | Free, open source, public on GitHub |
| `shots/quickstart.png` | The README Quick start section, live | One-command install; "let Claude install it" |
| `shots/kickoff-table.png` | The README kickoff questions table, live | It asks you a few questions first |
| `shots/commands.png`, `skills.png`, `guide.png` | The README skill table, the skills folder, AVATAR-AND-LIP-SYNC.md, live | 10 skills; the avatar guide |
| Installer output (typed in scene 3) | A real run of the public curl installer into a fresh clone (`install.sh`, 10 skills, Claude Code + Codex targets, tool checks) | One command installs it |
| `thumbs/reel_*.jpg` | Frames of `../intro-reel/intro-reel.mp4` | Videos it made |
| `thumbs/film_*.jpg` | Frames of the earlier 16:9 film | Videos it made |
| check.sh numbers | The real check of the intro reel v4: −14.4 LUFS, peak −1.8, longest still 0.0 s | It checks its own work |
| v1/v2/v3 notes | Real founder notes from making the intro reel | You give notes, it fixes them |
| The lip-sync card and the presenter | The author's own avatar poses (`../intro-reel/avatar/talk/`) driven by this video's mouth track | Lip-sync on every syllable |

The kickoff answers were not captured from a live Claude Code session, because the headless run failed with an expired sign-in. Scene 4 shows the questions as the README lists them, and the typed command is the real slash command.

**Rights:** the author's face, avatar and likeness are not licensed for reuse (see `../../LICENSE`, EXCLUSIONS). The voice audio is under ElevenLabs' terms.
