# Shared synth kit for the launch-video music scripts (instruments, filters, effects). Import with: from synth_kit import *
import sys
import numpy as np
from scipy.signal import butter, lfilter
import soundfile as sf

SR = 48000; DUR = 29.5; BPM = 128; BEAT = 60 / BPM; BAR = 4 * BEAT; S16 = BEAT / 4
N = int(SR * DUR); rng = np.random.default_rng(5)
mus = np.zeros(N); sfx = np.zeros(N)

def add(buf, at, sig, g=1.0):
    i = int(at * SR)
    if 0 <= i < N: sig = sig[: N - i]; buf[i:i + len(sig)] += sig * g
def t_(d): return np.arange(int(d * SR)) / SR
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def filt(x, f, kind='low'): b, a = butter(2, np.clip(np.array(f) / (SR / 2), 1e-4, .999), kind); return lfilter(b, a, x)

def kick(g=1.0):
    t = t_(0.32); f = 45 + 140 * np.exp(-t * 32)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8.5); click = np.exp(-t * 400) * 0.6
    return np.tanh(2.2 * (s + click)) * g
def clap():
    t = t_(0.28); n = rng.standard_normal(len(t)); env = np.zeros(len(t))
    for o in (0, 0.01, 0.021): env += (t >= o) * np.exp(-np.maximum(t - o, 0) * (70 if o < 0.021 else 16))
    return filt(n, [1000, 3200], 'band') * env
def snare():
    t = t_(0.18); return (filt(rng.standard_normal(len(t)), [1500, 7000], 'band') * 0.8 + np.sin(2 * np.pi * 190 * t) * 0.5) * np.exp(-t * 26)
def hat(open_=False):
    t = t_(0.22 if open_ else 0.05); return filt(rng.standard_normal(len(t)), 7500, 'high') * np.exp(-t * (14 if open_ else 90))
def bass(f, d=BEAT / 2 * 0.9):
    t = t_(d); env = np.minimum(1, t / 0.004) * np.exp(-t * 6)
    s = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7))           # saw-ish
    return np.tanh(1.8 * filt(s, 900)) * env
def pluck(f, d=0.32):
    t = t_(d); env = np.minimum(1, t / 0.002) * np.exp(-t * 11)
    return (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 20) + 0.25 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 40)) * env
def stab(freqs, d=0.22):
    t = t_(d); env = np.minimum(1, t / 0.003) * np.exp(-t * 9)
    s = sum(sum(np.sin(2 * np.pi * f * k * t * (1 + 0.003 * j)) / k for k in range(1, 10)) for j, f in enumerate(freqs))
    return filt(s, 3200) * env
def bell(f, d=1.2):
    t = t_(d); env = np.minimum(1, t / 0.002) * np.exp(-t * 3.5)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 7) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 14)) * env
def noise_sweep(d, f0, f1, up=True):
    t = t_(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); k = 16; seg = len(t) // k
    for i in range(k):
        c = f0 * (f1 / f0) ** (i / (k - 1)); out[i * seg:(i + 1) * seg] = filt(n, [c * .6, min(c * 1.7, 22000)], 'band')[i * seg:(i + 1) * seg]
    env = (t / d) ** 2 if up else np.sin(np.pi * t / d) ** 2
    return out * env
def impact():
    t = t_(1.6); sub = np.sin(2 * np.pi * np.cumsum(60 * np.exp(-t * 2) + 30) / SR) * np.exp(-t * 2.5)
    crash = filt(rng.standard_normal(len(t)), 4000, 'high') * np.exp(-t * 3)
    return sub * 0.9 + crash * 0.35
def pop(f=700):
    t = t_(0.09); fr = f * (1 + 1.3 * np.exp(-t * 60)); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 45)

