# Music bed + SFX for the 40 s intro reel. Usage: python score.py <tools-dir> <music.wav> <sfx.wav>
# Every sound marks something that happens on screen (cut, pop, stamp, type, tick, ding).
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, soundfile as sf
from synth_kit import SR, t_, filt, kick, hat, bass, pluck, hz, clap
import sfx_kit as fx
DUR = 40.2; N = int(SR * DUR); BPM = 120; BEAT = 60 / BPM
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
# scenes 2–7 keep their first-cut timings; WARP (data.js) maps the new voice onto them, so map each sound back too
import json, os, re
WARP = json.loads(re.search(r'window\.WARP=(\[.*?\]);', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.js')).read()).group(1))
def unwarp(old):
    for (a0, b0), (a1, b1) in zip(WARP, WARP[1:]):
        if old <= b1: return a0 + (a1 - a0) * (old - b0) / (b1 - b0)
    return WARP[-1][0]
_add = add
def addw(buf, at, sig, g=1.0): _add(buf, unwarp(at) if at >= 3.3 else at, sig, g)

add(sfx, 0.0, fx.bass_drop(), 0.45)                                                       # hook, frame one
add(sfx, 1.6, fx.pop(1200), 0.3)                                                          # "frame" accent
for i in range(33): add(sfx, 2.9 + i * 1.1 / 33, fx.click(), 0.1)                         # typing the line
for i in range(5): add(sfx, 4.48 + abs(i - 2) * 0.08, fx.pop(700 + i * 90, (i - 2) / 3), 0.3)   # cards fan out
add = addw   # everything below is on the first-cut clock
for at in (3.55, 8.0, 16.35, 24.65, 30.6, 34.15): _add(sfx, unwarp(at) - 0.15, fx.whoosh(), 0.55); add(sfx, at, fx.glitch(0.2), 0.25)
for i, at in enumerate((3.6, 3.84, 4.64, 4.88)): add(sfx, at, fx.swish(p=(-1) ** i * .3), 0.4)   # headline words
for at in (5.1, 5.3): add(sfx, at, fx.scratch(0.2), 0.3)                                  # timeline crossed out
add(sfx, 7.28, fx.thump(), 1.0); add(sfx, 7.28, fx.impact(), 0.5); add(sfx, 7.3, fx.chime_up(), 0.22)   # FREE stamp + confetti
for at in (8.15, 16.5, 24.75, 34.25): add(sfx, at, fx.pop(1100), 0.4)                   # step chips
for at in (9.2, 17.3): add(sfx, at, fx.pop(600), 0.45)                                    # objection bubbles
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
