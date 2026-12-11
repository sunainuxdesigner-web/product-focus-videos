# Music bed + SFX for the 25 s "how it works" video. Usage: python score.py <tools-dir> <music.wav> <sfx.wav>
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, soundfile as sf
from synth_kit import SR, t_, filt, kick, hat, bass, pluck, hz, stab
import sfx_kit as fx
DUR = 25.0; N = int(SR * DUR); BPM = 112; BEAT = 60 / BPM
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def add(buf, at, sig, g=1.0):
    if sig.ndim == 1: sig = np.stack([sig, sig], 1)
    i = int(at * SR); j = min(N, i + len(sig)); buf[i:j] += sig[:j - i] * g
def pad(freqs, d):
    t = t_(d); env = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    return filt(sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.3 * t) * 0.6) for f in freqs), 1800) * env * 0.18
CH = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]      # Am9 · Fmaj7 · Cmaj7 · G
bar = 4 * BEAT; b = 0
while b * bar < DUR - 1.5:
    at = b * bar; ch = CH[b % 4]
    add(mus, at, pad([hz(n) for n in ch], bar + 0.4))
    add(mus, at, bass(hz(ch[0] - 24), bar * 0.45), 0.35)
    if 3.5 <= at < 20.3:                                   # beat in the middle, none under the hook and the end line
        for k in range(4):
            add(mus, at + k * BEAT, kick(), 0.55)
            add(mus, at + k * BEAT + BEAT / 2, hat(), 0.18)
    for k, n in enumerate([0, 2, 3, 2]):
        add(mus, at + k * BEAT + BEAT * 0.5, pluck(hz(ch[n] + 12)), 0.10)
    b += 1
fade = np.minimum(1, np.minimum(np.arange(N) / (SR * 0.05), (N - np.arange(N)) / (SR * 1.5)))
mus *= fade[:, None]
# SFX: every sound marks something that happens on screen
for at in (3.5, 8.55, 10.12, 16.0, 17.3, 20.3): add(sfx, at - 0.12, fx.whoosh(), 0.6)            # scene changes
add(sfx, 0.0, fx.bass_drop(), 0.5)                                                                # hook
for i in range(0, 30): add(sfx, 3.55 + i * 0.037, fx.click(), 0.12)                              # typing the command
for i in range(8): add(sfx, 5.05 + i * 0.3, fx.pop(700 + i * 70, 0.3), 0.45)                    # eight skills
add(sfx, 7.75, fx.ding(84), 0.35)                                                                 # done
for i in range(4): add(sfx, 8.78 + i * 0.3, fx.pop(1000, -0.2), 0.35)                           # answers
add(sfx, 10.75, fx.shutter(), 0.5)                                                                # capture
for at in (12.35, 13.45, 14.7): add(sfx, at, fx.swish(), 0.4)                                   # script, voice, render
for i in range(4): add(sfx, 16.1 + i * 0.28, fx.ding(88 + i * 2, 0.5), 0.25)                    # checks
for i, at in enumerate((17.4, 17.75, 18.1)): add(sfx, at, fx.pop(600 + i * 100), 0.35)          # versions
add(sfx, 18.24, fx.thump(), 0.9)                                                                  # approved stamp
add(sfx, 20.3, fx.chime_up(), 0.3)                                                                # end card
sf.write(sys.argv[2], mus.astype(np.float32), SR); sf.write(sys.argv[3], sfx.astype(np.float32), SR)
print('wrote', sys.argv[2], sys.argv[3])
