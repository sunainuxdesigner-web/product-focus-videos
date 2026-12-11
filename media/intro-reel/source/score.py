# Music bed + SFX for the 47 s intro reel. Usage: python score.py <tools-dir> <music.wav> <sfx.wav>
# Every sound marks something that happens on screen (cut, pop, stamp, type, tick, ding).
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, soundfile as sf
from synth_kit import SR, t_, filt, kick, hat, bass, pluck, hz, clap
import sfx_kit as fx
DUR = 47.0; N = int(SR * DUR); BPM = 120; BEAT = 60 / BPM
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def add(buf, at, sig, g=1.0):
    if sig.ndim == 1: sig = np.stack([sig, sig], 1)
    i = int(at * SR)
    if i >= N: return
    j = min(N, i + len(sig)); buf[i:j] += sig[:j - i] * g
def pad(freqs, d):
    t = t_(d); env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return filt(sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.25 * t) * 0.5) for f in freqs), 2200) * env * 0.16
CH = [[57, 60, 64, 71], [53, 57, 60, 64], [48, 55, 59, 64], [55, 59, 62, 66]]
bar = 4 * BEAT; b = 0
while b * bar < DUR - 1:
    at = b * bar; ch = CH[b % 4]
    add(mus, at, pad([hz(n) for n in ch], bar + 0.3))
    for k in range(4):
        add(mus, at + k * BEAT, kick(), 0.5)
        add(mus, at + k * BEAT + BEAT / 2, hat(), 0.16)
        if k % 2: add(mus, at + k * BEAT, clap(), 0.18)
        add(mus, at + k * BEAT, bass(hz(ch[0] - 24), BEAT * 0.8), 0.3)
    for k, n in enumerate([0, 2, 3, 1, 2, 3, 0, 2]):
        add(mus, at + k * BEAT / 2, pluck(hz(ch[n] + 12)), 0.07)
    b += 1
fade = np.minimum(1, np.minimum(np.arange(N) / (SR * 0.02), (N - np.arange(N)) / (SR * 1.6)))
mus *= fade[:, None]
# scenes 1–2 run on the real clock; scenes 3–7 keep the first cut's animation timings, which WARP (data.js) maps onto this voice
import json, os, re
WARP = json.loads(re.search(r'window\.WARP=(\[.*?\]);', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.js')).read()).group(1))
def unwarp(old):
    for (a0, b0), (a1, b1) in zip(WARP, WARP[1:]):
        if old <= b1: return a0 + (a1 - a0) * (old - b0) / (b1 - b0)
    return WARP[-1][0]
_add = add
def addw(buf, at, sig, g=1.0): _add(buf, unwarp(at), sig, g)

# ---- real clock ----
add(sfx, 0.0, fx.bass_drop(), 0.45)                                                       # hook, frame one
for i in range(33): add(sfx, 0.15 + i * 1.1 / 33, fx.click(), 0.1)                        # the one typed line
for i in range(5): add(sfx, 1.44 + abs(i - 2) * 0.08, fx.pop(700 + i * 90, (i - 2) / 3), 0.3)   # "video": the cards fan out
add(sfx, 3.6, fx.thump(), 1.0); add(sfx, 3.6, fx.impact(), 0.5)                           # 0 FRAMES EDITED stamp
add(sfx, 4.32, fx.swish(p=-.3), 0.45); add(sfx, 4.5, fx.swish(p=.3), 0.35)                # "wild": cards wobble
add(sfx, 5.52, fx.pop(1100), 0.4); add(sfx, 6.8, fx.pop(1300), 0.3)                       # "stay, here's how"
for at in (7.85, 12.6, 21.9, 29.4, 39.2, 42.5): add(sfx, at - 0.15, fx.whoosh(), 0.55); add(sfx, at, fx.glitch(0.2), 0.25)   # cuts
for i, at in enumerate((8.32, 8.56, 8.8, 9.2)): add(sfx, at, fx.swish(p=(-1) ** i * .3), 0.4)   # headline words
add(sfx, 8.56, fx.thump(), 1.0); add(sfx, 8.56, fx.impact(), 0.5); add(sfx, 8.58, fx.chime_up(), 0.22)   # FREE stamp + confetti
for i, at in enumerate((10.0, 10.12, 10.24)): add(sfx, at, fx.swish(p=(i - 1) * .4), 0.4); add(sfx, at + 0.3, fx.pop(800 + i * 120), 0.25)   # three cards
add(sfx, 11.84, fx.scratch(0.25), 0.3)                                                    # "can't"
add(sfx, 19.84, fx.pop(900), 0.4)                                                         # "not even the crazy part"
add(sfx, 31.04, fx.thump(), 0.9); add(sfx, 31.04, fx.impact(), 0.45)                      # HOURS SAVED

# ---- first-cut clock (scenes 3–7) ----
add = addw
for at in (8.15, 16.5, 24.75, 34.25): add(sfx, at, fx.pop(1100), 0.4)                   # step chips
for at in (9.2, 17.3): add(sfx, at, fx.pop(600), 0.45)                                    # myth bubbles
for at in (11.3, 19.1): add(sfx, at, fx.scratch(0.25), 0.35)                              # crossed out
for i, at in enumerate((11.65, 12.95, 14.65)): add(sfx, at, fx.ding(84 + i * 3, 0.6), 0.3)   # checklist ticks
for i, at in enumerate((19.68, 20.4, 21.5, 23.2)): add(sfx, at, fx.swish(p=(-1) ** i * .4), 0.45); add(sfx, at + 0.3, fx.pop(800 + i * 80), 0.25)
add(sfx, 23.9, fx.pop(1300), 0.4)                                                         # "like me"
for s in (24.96, 26.32, 27.36, 29.2):                                                     # terminal lines
    for i in range(12): add(sfx, s + i * 0.045, fx.click(), 0.08)
    add(sfx, s + 0.55, fx.ding(91, 0.4), 0.18)
for i, at in enumerate((29.2, 29.52, 29.84)): add(sfx, at, fx.pop(900 + i * 120), 0.3)  # checks
for i, at in enumerate((30.65, 30.8, 30.95)): add(sfx, at, fx.pop(600 + i * 100), 0.3)  # versions
add(sfx, 31.2, fx.thump(), 0.9); add(sfx, 31.2, fx.impact(), 0.4)                         # APPROVED
add(sfx, 32.05, fx.shutter(), 0.4)                                                        # style lock
for i in range(6): add(sfx, 34.56 + i * 0.083, fx.click(), 0.14)                          # typing VIDEOS
add(sfx, 35.15, fx.pop(1000), 0.35)
add(sfx, 35.9, fx.kaching(), 0.35)                                                        # GitHub card
sf.write(sys.argv[2], mus.astype(np.float32), SR); sf.write(sys.argv[3], sfx.astype(np.float32), SR)
print('wrote', sys.argv[2], sys.argv[3])
