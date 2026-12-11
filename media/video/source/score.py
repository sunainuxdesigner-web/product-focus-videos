# Music bed + SFX for the 76 s launch video (16:9). Usage: python score.py <tools-dir> <music.wav> <sfx.wav>
# Every sound marks something that happens on screen (cut, pop, stamp, type, tick, ding).
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, soundfile as sf
from synth_kit import SR, t_, filt, kick, hat, bass, pluck, hz, clap
import sfx_kit as fx
DUR = 76.0; N = int(SR * DUR); BPM = 120; BEAT = 60 / BPM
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
# one sound per on-screen event; times are the voice's own (launch-video/source/words.json)
add(sfx, 0.0, fx.bass_drop(), 0.45)                                                        # hook, frame one
for i in range(33): add(sfx, 0.12 + i * 1.2 / 33, fx.click(), 0.1)                         # the typed line
for i in range(5): add(sfx, 1.44 + abs(i - 2) * 0.08, fx.pop(700 + i * 90, (i - 2) / 3), 0.3)   # "video": real videos fan out
add(sfx, 3.4, fx.thump(), 1.0); add(sfx, 3.4, fx.impact(), 0.5)                            # 0 FRAMES EDITED
add(sfx, 4.28, fx.swish(p=-.3), 0.45); add(sfx, 4.48, fx.swish(p=.3), 0.35)                # "wild"
add(sfx, 5.32, fx.pop(1100), 0.4); add(sfx, 7.9, fx.pop(1300), 0.3)                        # "stay" pill, "how you can do it too"
for at in (9.55, 22.15, 31.0, 41.85, 51.45, 62.95): add(sfx, at - 0.15, fx.whoosh(), 0.5); add(sfx, at, fx.glitch(0.2), 0.22)   # cuts
for i, at in enumerate((10.18, 10.68, 11.12)): add(sfx, at, fx.swish(p=(i - 1) * .4), 0.4)  # name words
add(sfx, 11.82, fx.pop(1000), 0.35); add(sfx, 12.4, fx.swish(p=-.4), 0.35)                 # skills chip, repo page
for i, at in enumerate((15.62, 16.36, 17.4, 18.52, 20.12)): add(sfx, at, fx.pop(800 + i * 90), 0.3)   # formats
add(sfx, 21.3, fx.pop(1300), 0.35)                                                         # "like me"
add(sfx, 22.3, fx.pop(1100), 0.4)                                                          # how to use it
for at in (23.9, 31.1, 41.96): add(sfx, at, fx.thump(), 0.6); add(sfx, at, fx.ding(88, 0.5), 0.2)   # step numbers
for i in range(40): add(sfx, 25.5 + i * 1.4 / 40, fx.click(), 0.08)                        # typing the install line
for i in range(5): add(sfx, 27.25 + i * 0.3, fx.ding(84 + i * 2, 0.35), 0.14)              # installer lines
add(sfx, 28.6, fx.pop(900), 0.4); add(sfx, 28.7, fx.swish(p=.4), 0.35)                     # "or ask Claude", README
for i in range(50): add(sfx, 33.5 + i * 3.0 / 50, fx.click(), 0.07)                        # typing the ask
for i, at in enumerate((37.34, 38.3, 39.94)): add(sfx, at + 0.15, fx.ding(84 + i * 3, 0.6), 0.28)   # ticks
add(sfx, 40.2, fx.swish(p=.4), 0.35)                                                       # kickoff questions
for i, at in enumerate((44.9, 45.66, 46.36, 47.06, 49.34)): add(sfx, at, fx.swish(p=(-1) ** i * .4), 0.4); add(sfx, at + 0.25, fx.pop(800 + i * 80), 0.25)   # five parts
add(sfx, 50.0, fx.pop(1200), 0.35)                                                         # mouth count
for i, at in enumerate((53.64, 53.9, 54.6, 56.0)): add(sfx, at, fx.ding(86 + i * 2, 0.4), 0.18)   # check lines
add(sfx, 55.92, fx.pop(1000), 0.35)                                                        # real product only
for i, at in enumerate((57.98, 58.18, 58.94)): add(sfx, at, fx.pop(600 + i * 100), 0.3)    # versions
add(sfx, 59.78, fx.thump(), 0.9); add(sfx, 59.78, fx.impact(), 0.4)                        # APPROVED
add(sfx, 61.3, fx.shutter(), 0.4)                                                          # style lock
for i, at in enumerate((63.82, 64.66, 65.3)): add(sfx, at, fx.pop(900 + i * 120), 0.3)     # tools
add(sfx, 66.7, fx.chime_up(), 0.22)                                                        # free & open source
add(sfx, 67.9, fx.swish(p=-.4), 0.35); add(sfx, 68.86, fx.kaching(), 0.35)                 # repo, install card
sf.write(sys.argv[2], mus.astype(np.float32), SR); sf.write(sys.argv[3], sfx.astype(np.float32), SR)
print('wrote', sys.argv[2], sys.argv[3])
