# The "Distractatron" check for a finished film (the CoComelon idea: find where a viewer would look away).
# Reads the film at 10 fps in grey at 96×54 and flags every stretch where nothing new lands on screen for longer than
# MAX seconds: no cut, no element popping in, no camera move. Small motion (a breathing button) doesn't count as "new".
# Usage: python distractatron.py <film.mp4> [MAX=3.0]
import subprocess, sys
import numpy as np
F = sys.argv[1]; MAX = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0; FPS = 10; Wd, H = 96, 54
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", F, "-vf", f"fps={FPS},scale={Wd}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, Wd).astype(np.float32)
d = np.abs(np.diff(v, axis=0))
# an "event": at least 0.6% of the frame changes noticeably between two samples
ev = (d > 18).mean(axis=(1, 2)) > float(__import__("os").environ.get("EV", ".0025"))
t_ev = (np.where(ev)[0] + 1) / FPS
gaps, last = [], 0.0
for t in list(t_ev) + [len(v) / FPS]:
    if t - last > MAX: gaps.append((last, t))
    last = t
print(f"{len(v) / FPS:.1f} s · {len(t_ev)} change samples · longest still stretch {max([b - a for a, b in gaps], default=0):.1f} s")
for a, b in gaps: print(f"  still {a:6.1f} – {b:6.1f}  ({b - a:.1f} s)")
